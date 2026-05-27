Research



*Central warehouse*- how to route so that all the orders are delivered so that costs are minimised. And utilise all the vehicles

Ev’s ki battery bohot Naldo jaati hai. So we need to go to charging stations so time and cost increase.

How to route so that time and cost is reduced. And distance.


EVRP ke algorithms. 
Ma’am will share her abstract also
Genetic , bean search, simulating annealing.
Reinforcement learning a b Karenge- at all points where to reach and how to make routes? 
Study rl first.
Then ma’am’s papers ki problem statements so that ps is clear.
Then I have to tell what I learnt about both
Then I have to survey lit how to solve this using rl. How others have done it and how we can implement it for our ps. 
Then, we will see how others have solved this and similar problems. I can use any ai. 
Our aim is to complete this 
We dont have historic data so we cant do reinforcement learning in traditional sense. We have to understand how other have done it in such cases. 
Smaller datasets with optimal results hai toh we can use them for penalty and rewards agar Hume karna pade toh.




MY NOTES:::

*Traditional Rl*: the strategy is stored in a lookup table (q table). Works well when state and actions are limited
*Deep rl*- instead of lookup table, deep neural network is used. Instead of looking up an 		exact state in a table, the agent passes the massive state into a neural network.
	The neural network acts as a non-linear function approximator, mapping that high-	dimensional state to a predicted reward or action probability.
*Rl*- computers learn through trial and error. Model interacts with world. Less rigid than supervised cuz doesn’t need data. But more expensive
*Supervised learning*- computers learn from human generated examples.

*Agent*- decision maker living in environment.
*State*- info about environmental or agent or both
Agent executes actions which will give rewards.
State passed through policy to decide action.
Rl used a lot in games, stock, llms to solve maths, 
**Methods on how the agent will learn**::
*Value based*- agent learns a function to evaluate actions to decide what to do.
	Given state and action, what the final reward will be.
	calculates for each stage.
	types: q learning and dqn.
*Policy based*- function to select actions
	given state, what action to do.
	will give probability.
	doesn’t calculate state for each stage.
	eg: reinforce
*Hybrid*:
	eg: Actor -Critic, PPO
	in actor critic: actor handles policy (policy based) and critic evaluates how good the 	state is(value based).
	
**Reinforcement learning through human feedback or agentic ai driven**
Agent observes env->chooses action->reviews feedback indicators->tweaks decision making framework.
*Multi agent rl*: multiple agents in the env. To one agent, all the the other agents are part of the environment. So their actions change the environment.
	types of MARL:
		cooperative, competitive and mixed (individual goals may align or clash 											depending on situation)
**Types based on where we get data**:
	model free rl: doesn’t understand env (how it works). Only focuses on actions. 					Learns by trial and error.
				value based, policy and hybrid are model free.
	model based: understands environment and uses this to predict the state and 					rewards before even choosing action.
	
**ma’am’s abstract**
*evrp*: cvrp + limited charging spots, limited battery so shorter distances, strategic routes for charging. 
*capacited evrp*: capacity constraints.
				traditionally: break into upper and lower level and solve. Issue: what type of solution for upper level will go to lower one?our way: step 1: we put it into z3 solver which is Microsoft built which gives math soln. We saw 10 customer nodes tak sahi hai.
		step 2: genetic algorithm- we did customer sequencing and charging station choosing simultaneously. 
*GVRP*: battery capacity and battery consumption rate but unlimited cargo. 
*VNS*: it is a framework that escapes local solutions and finds global minima.

**WHAT IS SUBTOUR ELIMINATION? MATHS PART IN Z3, SIMMULATING ANNEALING vs VNS**
**Similar problems**:
permutation-based local search operators, perturbation mechanism (source : Variable Neighborhood Search for the Electric Vehicle Routing Problem, graph embedding structure and deep Q-learning (the one proposed by Dai et al Hanjun Dai, Elias B Khalil, Yuyu Zhang, Bistra Dilkina, and Le Song. Learning combinatorial optimization algorithms over graphs. Advances in Neural Information Processing Systems,2017. doesnt work for our case since some nodes like depot may be visited mutliple times.)
In local: 2511.09570v1.pdf)CAN TRY AND SEE COMPUTER NETWROKING, INTERNET, GOOGLE OR TOOLS, email routing also has split deliveryGOOGLE OR TOOLS :https://developers.google.com/optimization/routing/vrpPAPERS::

**Reinforcement Learning for Solving the Vehicle Routing Problem (Nazari et al., 2018)**.
https://arxiv.org/pdf/1802.04240
	policy gradient algorithm to optimize its parameters

*Split delivery*: completing one customer’s order from different warehouses or on different dates. 
*Markov Decision Process*: depends on Markov Property. framework to make decisions in uncertainty. decisions like what should be next action, is action good or bad, what happens after action? Represented by a tuple containing states (s) actions, transition probabilities, rewards and discount factor. 
*Markov's Property*:future state depends only on the current state and action, not on past sequence of states that preceded it. Mathematically, the current state contains all information necessary to make an optimal decision
*RNN*: neural network for problems with sequential data. 
*Sequence to Sequence models*: Use two RNNs in most cases. one for encoding and one for decoding. input seq through encoder-> sequence of vectors or one fixed length vecotr. encoded info through decoder-> output sequence. It handles inputs and outputs of variable lengths. built using rnns. In vanilla Seq2seq models, source sequence appears once in the input and entire output state is dependent on one vector which is the last hidden state of encoder RNN. In some papers like Bahdanau et al. ([3] in Nazari's paper), they have used the encoder and decorder RNNs with attention mech to increase information from input sequence. Attention enables use of relevant information in decoder steps for better output sequences. Useful in llms.
*Pointer Network*: Proposed by Oriyal Vinyals et al. Model is inspired by seq2seq models. It is invariant to length of encoder sequence (???). So it can be used for combinatorial optimization problems since the output sequence length depends on source sequence. Vinyals used Pointer network in supervised fashion which gave good results in TSP but demarcates in our case. 
*Summary*: Used MDP, and RNN instead of doing sequence by sequence( feeding the entire map after any change) they feed the static variables once- where to deliver, and keep updating the dynamic variables. After a play’s req is fulfilled, it is masked. By maths. RL by rewards for shorter routes and punish for more fuel or distance. 
*long summary*: problem with pointer network is that it assumes static system. So they used Recurrent neural network decoder with attention mechanism. At each time step, the static element's embeddings ae fed into the RNN. Output of RNN decoder and dynamic embeddings are fed into attention mech. This gives feasible destinations for next decision point. Used special attentio mech for policy representation. 
for 50-100 customers, As compared to OR Tools vRP engine (amongst the best os vrp solver acc this paper), Nazari's method showed shorter tours for 61% instances. 
Observation: if multiple vehicles serve one node, their RL-based framework finds policies that outperform the solutions that
require single deliveries. "We obtain this appealing property, known as the split delivery, without any
hand engineering and no extra cost."
Didnt undertsand this bit:
		he proposed framework is appealing since we utilize a self-driven learning procedure that only
		requires the reward calculation based on the generated outputs; as long as we can observe the reward
		and verify the feasibility of a generated sequence, we can learn the desired meta-algorithm. For
		instance, if one does not know how to solve the VRP but can compute the cost of a given solution,
		then one can provide the signal required for solving the problem using our method. Unlike most
		classical heuristic methods, it is robust to problem changes, meaning that when the inputs change
		in any way, it can automatically adapt the solution. Using classical heuristics for VRP, the entire
		distance matrix must be recalculated and the system must be re-optimized from scratch, which is
		often impractical, especially if the problem size is large. In contrast, our proposed framework does
		not require an explicit distance matrix, and only one feed-forward pass of the network will update the
		routes based on the new data.
	and this
		
		Neural Combinatorial Optimization Over the last several years, multiple methods have been
		developed to tackle combinatorial optimization problems by using recent advances in artificial
		intelligence. The first attempt was proposed by Vinyals et al. [32], who introduce the concept of
		a Pointer Network, a model originally inspired by sequence-to-sequence models. Because it is
		invariant to the length of the encoder sequence, the Pointer Network enables the model to apply to
		combinatorial optimization problems, where the output sequence length is determined by the source
		sequence. They use the Pointer Network architecture in a supervised fashion to find near-optimal
		Traveling Salesman Problem (TSP) tours from ground truth optimal (or heuristic) solutions. This
		dependence on supervision prohibits the Pointer Network from finding better solutions than the ones
		provided during the training.
		Closest to our approach, Bello et al. [4] address this issue by developing a neural combinatorial
		optimization framework that uses RL to optimize a policy modeled by a Pointer Network. Using
		several classical combinatorial optimization problems such as TSP and the knapsack problem, they
		show the effectiveness and generality of their architecture.
		On a related topic, Dai et al. [11] solve optimization problems over graphs using a graph embedding
		structure [10] and a deep Q-learning (DQN) algorithm [25]. Even though VRP can be represented by
		a graph with weighted nodes and edges, their proposed model does not directly apply since in VRP, a
		particular node (e.g. the depot) might be visited multiple times.

*Pointer Network*: modified Seq2seq where output constraints change with every input. It uses attention mech. It takes input seq and converts it into vectors one by one. It has a personal pointer to keep track of where it is(attention). 
*Combinatorial Optimization Problems*-finding the best possible solution from a finite or countable set of discrete options.


**Source for Attention info**: https://www.geeksforgeeks.org/artificial-intelligence/ml-attention-mechanism/ https://www.youtube.com/watch?v=eMlx5fFNoYc
Attention: Allows model to focus on more important data by assigning different weights to different elements.  Used in models like Transofrmers and BERT. Helps understand context. 
Self attention: Enables each input element to attend to other aspects in the same sequence.
Soft Attention: Differentiable mechanism using softmax and is widely used in NLP and transformers.
So bascially in attention, input is encoded to generate hidden states (vectors). 
DOUBTS:  TRADITIONAL POINTER NETWORK, POONTER GENERATIR (NLP)
vecotr= embedding

**Enhanced vehicle routing for medical waste management via hybrid deep reinforcement learning and optimization algorithms (Khallaf et al., 2025)**
for transporting medical waste. So we ave strict volume and weight restrictions. 
Traditional Deep RL is good to compute short distances. 


gemini prompt:



### 📄 Paper 1: The Foundational Policy Gradient Approach

* **Title:** *Reinforcement Learning for Solving the Vehicle Routing Problem* (Nazari et al., 2018).
* **Summary:** This is a seminal paper that adapted early neural combinatorial optimization frameworks to handle the dynamic constraints of CVRP. Instead of using a standard static sequence encoder (like Pointer Networks), the authors proposed an architecture that separates **static features** (e.g., customer coordinates) from **dynamic features** (e.g., customer demands that drop to zero once visited, and the fluctuating remaining capacity of the vehicle). They trained a single policy model using a policy gradient algorithm (Reinforcement) that constructs routes sequentially in real time. It successfully outperformed classical heuristics like Google's OR-Tools on medium-sized CVRP instances.
* **Cited by:** 1,979+

### 📄 Paper 2: The Deep Q-Network Hybrid Approach

* **Title:** *Enhanced vehicle routing for medical waste management via hybrid deep reinforcement learning and optimization algorithms* (Khallaf et al., 2025).
* **Summary:** This paper tackles a real-world variation called the Closed Capacitated Vehicle Routing Problem (CCVRP), specifically for transporting hazardous medical waste. The authors noticed that traditional DRL agents often struggle with under-utilizing vehicle capacity in highly irregular environments. To fix this, they introduced a hybrid framework combining a **Deep Q-Network (DQN)** with **Fractional Knapsack dynamic programming**. While the DQN handles the spatial routing decisions, the knapsack optimizer maximizes the vehicle’s 3-ton capacity utilization, achieving up to 100% capacity efficiency and reducing the overall fleet size by up to 42%.
* **Cited by:** 14

### 📄 Paper 3: The Quantum Transformer Approach

* **Title:** *Quantum Reinforcement Learning with Transformers for the Capacitated Vehicle Routing Problem* (Andrés, 2026).
* **Summary:** Representing the cutting edge of modern architectures, this paper introduces **Quantum-enhanced RL** to solve multi-vehicle CVRP. The author implements an Advantage Actor-Critic (A2C) agent utilizing **Transformer architectures** with self- and cross-attention mechanisms to map out the intricate relationships between vehicles, clients, and depots. The study compares classical, full-quantum, and hybrid models. The findings reveal that the hybrid quantum-classical model generates highly robust route organization, cutting down on route overlap and outperforming purely classical baselines.

---

## 2. Problems Similar to VRP with Limited Battery, Capacity, and Fuel

When you add constraints like limited energy (battery/fuel) and carrying capacity to vehicle routing, the math changes completely. Vehicles can no longer complete an entire route on a single charge or single cargo load; they must plan detour stops to "replenish" their resources.

The most prominent variations of these problems in operations research include:

### 🔋 The Electric Vehicle Routing Problem (EVRP)

* **The Core Concept:** Vehicles are powered by electric batteries with a limited driving range. As the vehicle travels, battery charge decreases as a function of distance, load weight, or terrain.
* **The Challenge:** The optimization must not only choose which customer to visit next but also decide *when* and *where* to visit mid-route **Charging Stations (CS)** to avoid draining the battery.
* **RL Application:** Researchers widely use DRL here because charging is highly complex—agents must calculate the non-linear charging time curves (charging a battery from 80% to 100% takes much longer than 10% to 30%) alongside time-window constraints (Lin et al., 2022).

### 🚛 The Capacitated Electric Vehicle Routing Problem (CEVRP)

* **The Core Concept:** A direct mashup of your exact constraints. Vehicles have **both** a strict payload capacity limit (weight/volume of goods) and a strict battery range limit (Aslan Yıldız et al., 2025).
* **The Challenge:** The vehicle faces two distinct "empty" triggers. If it runs out of goods, it *must* return to the Central Depot. If it runs out of battery, it *must* route to a Recharging Station. Balancing these two separate replenishment cycles drastically restricts the viable solution space.

### ⛽ The Green Vehicle Routing Problem (GVRP)

* **The Core Concept:** Originally formulated for alternative-fuel vehicles (like LNG, hydrogen, or early limited-range biofuels) that suffer from limited fueling infrastructure.
* **The Challenge:** Similar to EVRP, the vehicle has a limited fuel tank capacity and must visit specialized Alternative Fueling Stations (AFS). However, unlike EVs (which experience long, variable charging durations), refueling a tank is usually treated as a flat, constant service time, shifting the mathematical focus heavily onto distance mapping over time tracking.

### ❄️ Low-Carbon Heterogeneous Multi-Compartment VRP (LC-HMCVRP)

* **The Core Concept:** Often found in modern cold-chain logistics (like grocery or medicine delivery) where a single truck carries a mix of goods requiring different environments (e.g., frozen, chilled, ambient).
* **The Challenge:** Capacity is restricted by individual, insulated compartments inside the truck. Furthermore, fuel/energy consumption is non-linear—it drastically increases depending on the heavy weight of the cargo and the extra fuel required to power the refrigeration units (Hu, 2025).

---

## References

* Aslan Yıldız, Ö., Sarıçiçek, İ., & Yazıcı, A. (2025). A Reinforcement Learning-Based Solution for the Capacitated Electric Vehicle Routing Problem from the Last-Mile Delivery Perspective. *Applied Sciences*, *15*(3), 1068. [https://doi.org/10.3390/app15031068](https://www.google.com/search?q=https://doi.org/10.3390/app15031068)
* *Cited by: 20*


* Andrés, E. (2026). Quantum Reinforcement Learning with Transformers for the Capacitated Vehicle Routing Problem. *arXiv preprint arXiv:2602.05920*.
* *Cited by: 0*


* Hu, J. (2025). A Deep Reinforcement-Learning-Based Route Optimization Model for Multi-Compartment Cold Chain Distribution. *Mathematics*, *13*(13), 2039.
* *Cited by: 7*


* Khallaf, N., Abd-El Rouf, O., Algarni, A. D., Hadhoud, M., & Kafafy, A. (2025). Enhanced vehicle routing for medical waste management via hybrid deep reinforcement learning and optimization algorithms. *Frontiers in Artificial Intelligence*, *8*, Article 1496653. [https://doi.org/10.3389/frai.2025.1496653]()
* *Cited by: 14*


* Lin, B., Ghaddar, B., & Nathwani, J. (2022). Deep Reinforcement Learning for the Electric Vehicle Routing Problem With Time Windows. *IEEE Transactions on Intelligent Transportation Systems*, *23*(11), 11528-11538. [https://doi.org/10.1109/tits.2021.3105232]()
* *Cited by: 258*


* Nazari, M. R., Oroojlooy, A., Snyder, L. V., & Takáč, M. (2018). Reinforcement Learning for Solving the Vehicle Routing Problem. *Advances in Neural Information Processing Systems (NeurIPS 2018)*, 31.
* *Cited by: 1979*