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
*Gradient Clipping*: Prevents instability caused by exploding gradients. When backprop prduces large gradients, it caps or rescales them before updating model weights. Prevent NaN values and wild jumps in parameter updates
*Sequential Model*: linear stack of layers. linear means output one one layer is input of the other. Each layer has exactly one input and output tensor. use if building simple, standard feedforward neural networks (like a Multilayer Perceptron) or basic Convolutional Neural Networks (CNNs).
*Q learning*: has q value-> tells about expected reward is certain action is taken in certain state.
				q table: lookup table where q values are stored
							Rows = different situations (states) the agent can encounter
							Columns = different actions the agent can take
							Values = how good that action is in that situation (expected future reward)
				formula to update the q values. alpha is learning rate: Determines to what extent newly acquired information overrides old information (ranges from 0 to 1).
				γ (Discount Factor): Determines the importance of future rewards (ranges from 0 to 1). A factor close to 0 makes the agent focus on immediate rewards, while a factor close to 1 makes it consider long-term rewards.
				max_{a} Q(S', a): The maximum expected reward for the best action available in the next state (S').
				𝑄(𝑆,𝐴)←𝑄(𝑆,𝐴)+𝛼[𝑅+𝛾max𝑎𝑄(𝑆′,𝑎)−𝑄(𝑆,𝐴)]
*DQNA*: Deep neural networks +q learning
*Sigmoid function*: maps values to 0 and 1. 1/(1+e^x)
*ReLu*: positive values are unchanges, negative become 0
*Policy gradient*: method in RL to optimize policy. Useful in continuous action spaces or complex tasks. Usually Value based methods that change state are used (This is not that). 
*rollout/episode*: using policy to predict trajectory
*OpenAI gym*: gives environment to build reinforcement learning programs. 
*Traditional Rl*: the strategy is stored in a lookup table (q table). Works well when state and actions are limited
*Deep rl*- instead of lookup table, deep neural network is used. Instead of looking up an 		exact state in a table, the agent passes the massive state into a neural network.
	The neural network acts as a non-linear function approximator, mapping that high-	dimensional state to a predicted reward or action probability.
*Rl*- computers learn through trial and error. Model interacts with world. Less rigid than supervised cuz doesn’t need data. But more expensive
*Supervised learning*- computers learn from human generated examples.
*Loss Function*- 
*Agent*- decision maker living in environment. 
*State*- info about environmental or agent or both
Agent executes actions which will give rewards. it also observes the environment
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

CONSTRAINTS!!!!!!!!!!
->	1. All vehicles will start and end at out depot
->	2. Customer node must be visited only once by only one vehicle
	3. Vehicles start fully charged
	4. Battery cant be negative. If battery is insufficient to reach next customer, it must be fully charged first.
->	5. Capacity constraint
	6. Vehicles leave charging stations fully charged. 
	7. Charging stations can be visited multiple times.
->	8. we arent solving in real time. we have static demands
AIMS!!!!!!!!
	1. Minimize delta b/w max and min route distance.
	2. Minimize max route distance
	3. Load balancing
->	4. minimize total distance. !!!

**Similar problems**:

In local: 2511.09570v1.pdf)CAN TRY AND SEE COMPUTER NETWROKING, INTERNET, GOOGLE OR TOOLS, email routing also has split deliveryGOOGLE OR TOOLS :https://developers.google.com/optimization/routing/vrpPAPERS::

**Reinforcement Learning for Solving the Vehicle Routing Problem (Nazari et al., 2018)**.
https://arxiv.org/pdf/1802.04240
	policy gradient algorithm to optimize its parameters

*Split delivery*: completing one customer’s order from different warehouses or on different dates. 
*Markov Decision Process*: depends on Markov Property. framework to make decisions in uncertainty. decisions like what should be next action, is action good or bad, what happens after action? Represented by a tuple containing states (s) actions, transition probabilities, rewards and discount factor. 
*Markov's Property*:future state depends only on the current state and action, not on past sequence of states that preceded it. Mathematically, the current state contains all information necessary to make an optimal decision
*RNN*: neural network for problems with sequential data. 
*Sequence to Sequence models*: Use two RNNs in most cases. one for encoding and one for decoding. input seq through encoder-> sequence of vectors or one fixed length vecotr. encoded info through decoder-> output sequence. It handles inputs and outputs of variable lengths. built using rnns. In vanilla Seq2seq models, source sequence appears once in the input and entire output state is dependent on one vector which is the last hidden state of encoder RNN. In some papers like Bahdanau et al. ([3] in Nazari's paper), they have used the encoder and decorder RNNs with attention mech to increase information from input sequence. Attention enables use of relevant information in decoder steps for better output sequences. Useful in llms.
*Pointer Network*: Proposed by Oriyal Vinyals et al. Model is inspired by seq2seq models. It is invariant to length of encoder sequence (???). So it can be used for combinatorial optimization problems since the output sequence length depends on source sequence. Vinyals used Pointer network in supervised fashion which gave good results in TSP but demarcates in our case. Modified Seq2seq where output constraints change with every input. It uses attention mech. It takes input seq and converts it into vectors one by one. It has a personal pointer to keep track of where it is(attention).  https://docs.google.com/document/d/1Cxp7EcgdHPf-Iv71eagbSjJFtlPf3wjHiwZ4xBdsTaA/edit?tab=t.0#heading=h.uodqrcllzt4f
*Combinatorial Optimization Problems*-finding the best possible solution from a finite or countable set of discrete options.
*Stochastic policy*: decision rule in RL. instead of selecting a single action, it gives probability distribution for actions depending on the state.
*state transition function*: mathematical formula that tells how the system changes its state due to some input, action or time.
*affine function*: mathematical function that represents linear tranformation after translation. ![alt text](image.png)
*Summary*: Used MDP, and RNN instead of doing sequence by sequence( feeding the entire map after any change) they feed the static variables once- where to deliver, and keep updating the dynamic variables. After a play’s req is fulfilled, it is masked. By maths. RL by rewards for shorter routes and punish for more fuel or distance. This model can handle combinatorial optimization problems in both a more classical static setting as well as in dynamically changing ones. Can be applied to problems in which state transition function is unknown or subject to external noise because transition function is not explicitely used in training. 
*long summary*: problem with pointer network is that it assumes static system. So they used Recurrent neural network decoder with attention mechanism. At each time step, the static element's embeddings ae fed into the RNN. Output of RNN decoder and dynamic embeddings are fed into attention mech. This gives feasible destinations for next decision point. Used special attentio mech for policy representation. 
for 50-100 customers, As compared to OR Tools vRP engine (amongst the best os vrp solver acc this paper), Nazari's method showed shorter tours for 61% instances. 
Observation: if multiple vehicles serve one node, their RL-based framework finds policies that outperform the solutions that
require single deliveries. "We obtain this appealing property, known as the split delivery, without any
hand engineering and no extra cost."
*Model portion summary*: X .= {xi,i= 1,···,M} are the inputs.{xit. = (si,dit),t= 0,1,···} represents each input. Here si is static element and d is dynamic elements. xit can be thought of as a vector. t is time. terminating condition is that there is no more demand to satisfy. output sequence length may vary wrt input sequence length due to vehicle going back to depot for refills. dynamic elements are because of invironment or decoding procedure. Yt: decoded sequence upto time t. pi is the stochastic policy used to generate Y. pi * is optimal policy that will give probabilty 1 for the optimal solution (it is 100% sure and not acheived. it is the goal). probability of next output given set of outputs till now, input and time is calculated using attention mechanism. Using softmax on g which is an affine function acting on the state of decoder at given time and input sequence. ht summarises the information of prviously decoded steps. 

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


**A Unified Knowledge Embedded Reinforcement Learning-based Framework for Generalized Capacitated Vehicle Routing Problems (Wen Wang et al, 2026)**
*knowledge-embedded framework*: merging domain knowledge with ml.
*Latent embedding space*: mathematical multi dimensional env where abstract cocpets or data are mapped by translating into vectors.
*learnable linear layers*:building blocks of neural networks.  
*Route-First Cluster-Second heuristics*: divides problem into two subproblems: route-first and clusters-second
*MLP*: Multi layer perceptron, converts mixed raw data to and converts them to standard list of numbers also called as embeddings. 
*Routefinder Transformer Blocks*: This is a network structure that lets the locations "talk" to one another. Through *Multi-Head Self-Attention* (MHA), every single customer looks at every other customer's location and demand. This allows the model to map out spatial relationships, identifying which nodes are close neighbors or clustered together.  
*Graph-level Embedding (g)*: The encoder averages all the final customer profiles together to create a single summary vector. This gives the AI a big-picture overview of the entire map layout before it starts driving.  
PDF
*short Summary*: look at the constraints. They are different from ours. Ai only creates a global sequence of all customer nodes. Then dynamic programming algorithm looks at the constraints and finds routes for a vehicle to follow. DP solves through recursion. the minimum cost found by DP is fed to the rl as a reward


*Long Summary*: The RL component focuses on the route-first stage, where the objective is to generate a sequence that visits all customer nodes exactly once, resulting in a permutation of customer indices. 
symbols: pi-> minimum total cost to serve first i customers
		 C bar(j+1, i) total cost of serving nodes from j+1 to i as a single vehicle route subject to the constraints. 
general cvrp: vo is depot, edge has non negative cost. Node is assigned 2D coordinate and euclidean distance is cost. 
			All vehicles have capacity Q.
			customer has non zero demand qi< equal to Q
			Dmeand must be satisfied by one vehicle
			Vehicle starts and returns to depot. 
			Total demand of customers cant exceed capacity

Wang's cvrp: each customer is visited exactly once
			the total demand on each route does not exceed vehicle capacity	
			Additional demands are followed:
				Return to depot is not compulsory
				Customers may require pickup or delivery (backhaul)
				Distance limits (travel distance of each route cant exceed a predefined threshold)
				Time window(customer must be served within a time interval)
				AIM: Minimize total cost over all vehicle routes. 

RL Framework: selects one customer node at a time, and action at at step t based on context ct, (at belongs to Vt)
		Aim of rl framework:maximize the expected reward over all possible construction sequences.
		state 
		Encoder: The encoder maps the raw node features into a latent embedding space. node depicts ith customer by xi, yi, qi(cost), ri(start time), si(service duration), di(deadline for node) (r^6). Depot is depicted by  xo, yo, O, B, L, TW, l (R^7).
		![alt text](image-1.png)
Dynamic Problem Solver: minimum total cost to serve first i nodes is the minimum of (mimimum total cost to serve first j nodes + cost of serving j+1 nodes to i nodes as a single vehicle route.)(section 4.3). If there is no single vehicle rpoute possible from j+1 to i then c bar = positive infinity. 
![alt text](wangDynamicAlgo.png)

------------------------------Dynamic ALgo for wang's paper explanation!!!!!
Initialize p[0] = 0, and p[i] = +∞ for all i = 1 to n
 
**What it means:** You allocate an array `p` of size $n + 1$ (where $n$ is the total number of customers).

`p[i]` represents the *minimum total cost* required to fully serve the first $i$ customers in your sequence.

**Logic:** The cost to serve 0 customers is `0`. Every other position is initialized to infinity ($+\infty$) because you haven't calculated any valid routes yet.


for t = 0 to n - 1 do
 
**What it means:** The variable `t` represents the index of a customer *after which* a brand-new vehicle route will start.


* For example, if $t=0$, you are looking at paths starting from the very first customer. If $t=3$, you assume that the first 3 customers have already been optimally served (with a cost stored in `p[3]`), and you are testing a new vehicle route that begins at customer index 4.



---

### 🧼 The Sub-Route Reset (Line 3)

```text
Initialize load_out = 0, load_in = 0, t_now = 0, cost = 0

```

* 
**What it means:** Every time you move your pointer `t` to check a new starting boundary, you reset the state of the *current vehicle*.


* You clear out its accumulated outbound delivery load, its inbound pickup load, its running route clock, and the individual route travel cost back to zero.



---

### 🔄 The Inner Loop: Extending the Route (Line 4)

```text
for i = t + 1 to n do

```

* 
**What it means:** You are checking what happens if a single vehicle drives out and tries to serve a continuous block of customers from index `t + 1` all the way up to index `i`.



---

### 📦 Step A: Demand & Precedence Checks (Lines 5 - 7)

```text
load_out = load_out + max(q_ai, 0)
load_in = load_in + max(-q_ai, 0)
if load_out > Q or load_in > Q or precedence violated then break

```

* 
**What it means:** You add the current customer's demand to your running vehicle load variables. If a customer node has positive demand ($q_{a_i}$), it increases your outbound delivery load (`load_out`). If it has negative demand, it increases your inbound pickup load (`load_in`).


* 
**The Break Point:** If `load_out` or `load_in` exceeds the vehicle capacity $Q$, this route is physically impossible. If it's a Backhaul variant and you violate delivery/pickup sequencing rules, it's also impossible.


* Because adding *more* customers will only make the load heavier, you **`break`** out of the inner loop entirely and advance the outer loop.



---

### 🗺️ Step B: Distance & Time Checks (Lines 8 - 17)

```text
cost = cost + c_{a_{i-1}, a_i}
if TW active then
    t_now = max(t_now, r_ai) + s_ai
    if t_now > d_ai then break
if L active and cost > limit then break

```

* 
**What it means:** You calculate the distance from the previous customer $a_{i-1}$ to the current customer $a_i$ and add it to your running `cost` accumulator. *(Note: For the very first customer where $i = t+1$, the "previous node" is treated as the depot $v_0$)*.


* 
**Time Windows (`TW`):** If time constraints are turned on, your vehicle arrives at the node. If it arrives earlier than the customer's start window ($r_{a_i}$), it must wait. Then it spends time serving them ($s_{a_i}$). If this running clock `t_now` busts past the deadline ($d_{a_i}$), you **`break`**.


* 
**Distance Limit (`L`):** If distance limits are on and your current accumulated track length exceeds the maximum threshold, you **`break`**.



---

### 🏁 Step C: The Dynamic Programming Update (Lines 18 - 22)

If you made it past all the `break` guards, it means the sequence from `t + 1` to `i` is a perfectly legal, valid route for a single vehicle. Now you update your master tracking array `p`:

```text
if O active then
    p[i] = min(p[i], p[t] + cost)
else
    p[i] = min(p[i], p[t] + cost + c_{a_i, 0})

```

* 
**Open Routes (`O`):** If it is an Open VRP variant, vehicles don't need to drive back to the depot. The cost of this leg is just the cost of driving to customer $a_i$.


* 
**Standard Closed Routes:** If vehicles *must* return to the depot, you have to temporarily add the distance from the final customer $a_i$ back to the depot ($c_{a_i, 0}$).


* 
**The Math (`min`):** You look at the current value sitting in `p[i]`. You compare it against:



$$\text{Alternative Cost} = \text{Optimal cost of serving everything up to } t \text{ (stored in } p[t]\text{)} + \text{Cost of this new segment}$$


If this new alternative is cheaper, you overwrite `p[i]` with it.



---

### 📤 The Return Value (Line 26)

```text
return p[n]

```

Once both loops execute fully, `p[n]` will hold the mathematically absolute lowest possible routing cost for the entire sequence. This single scalar number is what you invert to become your Reinforcement Learning reward.

-------------------------------------end of wang's dynamic algo


**Routefinder**
	they add depot whenever vehicle capacity is exhausted. 


Things to try: let the model exploit the capacity and then add negative rewards for tht.

GEMINI!!!
### Combinatorial Optimization & NP-Hardness

A **combinatorial optimization** problem involves finding an optimal object from a finite, yet massive, set of possibilities (e.g., finding the shortest path among trillions of choices).

The paper identifies the **Capacitated Vehicle Routing Problem (CVRP)** as **NP-hard**. In computer science, this means there is no known algorithm that can find the absolute perfect solution in polynomial time (meaning calculation times explode exponentially as the number of customers $n$ increases).

### The Problem Formulations

The paper handles a complete graph $G = (V, E)$, where $V = \{v_0, v_1, \dots, v_n\}$ represents the nodes.

* **$v_0$**: The central depot (warehouse).
* **$\{v_1, \dots, v_n\}$**: The $n$ geographically distributed customers.
* **$c_{ij}$**: The travel cost (Euclidean distance) between node $i$ and node $j$.
* **$Q$**: The fixed, identical weight capacity of each delivery vehicle.
* **$q_i$**: The specific package demand of customer $i$.

The core objective function minimizes the total travel cost across a collection of feasible vehicle routes $\{R_k\}_{k=1}^K$:

$$\min \sum_{k=1}^K C_k \quad \text{where} \quad C_k = \sum_{(i,j) \in R_k} c_{i,j}$$

### The 4 Main Real-World Constraints handled by this paper:

Traditional models only handle distance and capacity. This paper establishes a **Unified Environment** that can activate or deactivate 4 distinct constraints seamlessly, yielding 16 distinct problem variations:
**-------constraints dont match-------**
| Constraint Flag | Name | Technical Meaning |
| --- | --- | --- |
| **O** | **Open Routes** | Vehicles complete their services at the final customer node and are *not* required to drive back to the depot ($v_0$). |
| **B** | **Backhaul Demands** | Customer requests involve both deliveries and pickups. A negative value ($-q_i$) indicates a pickup. The vehicle cannot exceed capacity $Q$ during either phase. |
| **L** | **Distance Limits** | The total accumulative route cost $C_k$ traversed by a single vehicle $k$ cannot exceed a hard maximum threshold $l$. |
| **TW** | **Time Windows** | Each customer $i$ has a start time $r_i$, service duration $s_i$, and strict deadline $d_i$. A vehicle arriving before $r_i$ must wait; arriving after $d_i$ causes total route invalidity. |

---

## 2. Paradigms of Neural Combinatorial Optimization (NCO)

The paper outlines the history of using AI for these problems. Understanding these three paradigms helps clarify where this paper fits:

1. **Learning to Construct (L2C):** The AI generates a solution step-by-step from scratch (e.g., choosing customer 1, then customer 5). **This paper operates within the L2C paradigm.**
2. **Learning to Improve (L2I):** An initial solution is handed to the AI, and the network learns how to swap or rewrite paths (like executing a local 2-OPT swap) to iteratively optimize it.
3. **Learning to Predict (L2P):** The neural network serves as an assistant to a classical operations research algorithm, predicting edge probabilities or parameters to speed up classical calculations.

### The Failure of Pure "End-to-End" L2C Models

Prior baseline models like **POMO**, **MTPOMO**, and **RouteFinder** tried to construct routes end-to-end. The network had to learn both the spatial paths *and* keep track of complex constraints (like computing remaining capacities or checking time clocks) inside its latent neural weights.

The authors argue that relying purely on model-driven data forces the AI to struggle with explicit mathematical rule boundaries, limiting overall accuracy.

---

## 3. The Core Proposed Framework: RFCS Decomposition

Instead of end-to-end learning, this paper revives a classical heuristic philosophy: **Route-First, Cluster-Second (RFCS)**. It cleanly divides the computational labor between AI and exact math.

### Component 1: The Route-First Module (The AI)

The Reinforcement Learning agent acts as a constructive solver. Its *only* responsibility is to output a single global permutation sequence of all customer nodes:

$$\pi = (a_1, a_2, \dots, a_n)$$

It does not decide which vehicle goes where, and it does not explicitly track truck capacity limits when emitting this sequence. It focuses entirely on finding a structural order.

### Component 2: The Cluster-Second Module (The Dynamic Programming)

Once the global sequence $\pi$ is complete, it is passed directly to an exact, polynomial-time **Dynamic Programming (DP)** algorithm.

The DP evaluates the sequence linearly. Let $p[i]$ be the absolute minimum cost to serve the first $i$ customers in sequence $\pi$. The DP recursively steps through the sequence using the following formulation:

$$p[i] = \min_{j < i} \{ p[j] + C(j+1, i) \}$$

Where $C(j+1, i)$ is the exact cost of dedicating a single vehicle route to the sub-sequence $(\pi_{j+1}, \dots, \pi_i)$.

#### Explicit Handling of Constraints (Algorithm 1)

To integrate the complex real-world constraints without retraining the AI, the DP enforces hard algorithmic checks:

* **Loads:** Tracks cumulative linehaul deliveries ($l_o$) and backhaul pickups ($l_i$). If $l_o > Q$ or $l_i > Q$, the route is invalid.
* **Time:** Updates the current time clock sequentially: $t_{now} = \max(t_{now}, r_{a_i}) + s_{a_i}$. If $t_{now} > d_{a_i}$, the deadline is missed.
* **Feasibility Penalty:** If *any* constraint is violated, the function immediately sets $C(j+1, i) = +\infty$.

Because it computes this systematically across the array, the DP finds the mathematically optimal split locations for that specific sequence in $O(n^2)$ time.

### The Unified Reward Loop

The final minimum routing cost calculated at the end of the DP array ($p[n]$) is inverted and fed directly back to the RL agent as its scalar reward signal:

$$R(\tau) = -p[n]$$

This closes the loop: the AI doesn't learn to solve a simple Traveling Salesman Problem (TSP). Through reinforcement learning, it alters its neural weights to generate permutations that are **specifically optimized to be split by the DP module**.

---

## 4. Deep Architecture Design

The model utilizes a customized Transformer Encoder-Decoder architecture engineered to handle any mixture of the 16 problem variations using a single unified weight set.

```
[Node Attributes x_i] ──> [MLP Projections] ──> [Transformer Encoder x N] ──> Node Embeddings (H)
                                                                                     │
[History Context c_t] <── [LSTM Hidden State Update] <── [Decoder Steps] <───────────┘

```

### The Encoder

The network converts heterogeneous, variable-length raw inputs into uniform vector spaces using distinct Multi-Layer Perceptrons (MLPs):

$$\mathbf{h}_i^{(0)} = \begin{cases} \text{MLP}_{\text{customer}}([x_i, y_i, q_i, r_i, s_i, d_i]), & i \neq 0 \\ \text{MLP}_{\text{depot}}([x_0, y_0, O, B, L, TW, l]), & i = 0 \end{cases}$$

When an instance deactivates a constraint (e.g., no time windows), default values act as placeholders. This sequence of initial embeddings $\mathbf{H}^{(0)}$ passes through $N$ **Routefinder Transformer** blocks. Each block applies Multi-Head Self-Attention (MHA), Root Mean Square Normalization (RMSNorm), and Gated Feed-Forward Networks using SwiGLU activations to generate a finalized structural node embedding matrix $\mathbf{H} \in \mathbb{R}^{(n+1) \times d}$.

### The Decoder & The Partial Observability Fix

A major flaw with standard RFCS decomposition is **Partial Observability**: at step $t$, when the AI is picking the next customer node, it cannot accurately evaluate the fitness of its choice because the DP splitting evaluation only occurs *after* all $n$ nodes are chosen.

To resolve this blind spot, the authors introduce a **History-Enhanced Context Processing Module** driven by a **Long Short-Term Memory (LSTM)** recurrent network. At decoding step $t$, the context state vector $\mathbf{c}_t$ is computed via:

$$\mathbf{c}_t = \text{LSTM}([\mathbf{g}, \mathbf{h}_0, \mathbf{h}_{\text{current}}, \mathbf{d}_t])$$

* **$\mathbf{g}$**: The global graph-level embedding (mean pooling of $\mathbf{H}$).
* **$\mathbf{h}_0$**: The permanent embedding of the central depot.
* **$\mathbf{h}_{\text{current}}$**: The embedding of the node selected at step $t-1$.
* **$\mathbf{d}_t$**: A linear layer encoding current cumulative loads ($\text{Linear}([n_0, n_1])$).

The LSTM maintains an evolving internal temporal hidden state across the decoding steps. This allows the network to automatically maintain a running memory of past decisions and accurately infer latent downstream consequences without manually designed feature engineering.

### Action Selection

The context vector $\mathbf{c}_t$ queries the node embedding matrix $\mathbf{H}$ using Multi-Head Attention to output compatibility scores:

$$\mathbf{y}_t = \text{MHA}(\mathbf{c}_t, \mathbf{H}, \mathbf{H}, \text{mask}=\mathbf{m}_t)$$

The final probability distribution for selecting the next action $a_t$ uses a scaled hyperbolic tangent clipping mechanism to control exploration:

$$\pi_\theta(a_t \mid s_t) \propto \exp\left(\alpha \cdot \tanh\left(\mathbf{y}_t^\top \mathbf{H}\right)\right)$$

Any previously visited node is masked out ($\mathbf{m}_t$) by forcing its score to $-\infty$. The entire network is optimized using policy gradients via the REINFORCE paradigm:

$$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim \pi_\theta} \left[ \sum_{t=0}^T \nabla_\theta \log \pi_\theta(a_t \mid \mathbf{c}_t) (R(\tau) - b) \right]$$

Where $b$ is a baseline value derived from the average cost of eight stochastic rollouts to reduce gradient variance.

---

## 5. Critical Analysis of Experimental Metrics

The paper validates its design choices through distinct empirical metrics that prove why this hybrid setup functions efficiently:

### Solution Quality & Optimality Gaps (RQ1)

Evaluated across 1,000 unseen testing instances for all 16 variants, the framework achieved a dominant reduction in the **Optimality Gap** (how far a solution's cost is from the absolute best-known mathematical baseline).

* The framework cut down the average learning-based optimality gap from **2.60%** (RouteFinder) and **3.01%** (MvMoE) down to **1.82%**.
* It matched or outperformed baselines in 15 out of 16 combinations, falling slightly short only in the pure distance-limited variant (**VRPL**).

### Zero-Shot Generalization & Scalability (RQ2)

Because the structural neural network is insulated from direct capacity constraint calculations, it exhibits immense **zero-shot transfer capability**—the ability to perform well on data distributions it never encountered during training:

* **Unseen Capacities:** When trained explicitly on a vehicle capacity of $Q=40$ and tested on capacities up to $Q=90$, it consistently maintained lower costs than its competitors (achieving an optimal **7.154** cost at $Q=90$).
* **Large Scale Extrapolation:** When trained on small 50-node problems and immediately evaluated on complex **500-node** and **1,000-node** instances without any parameter fine-tuning, it vastly outperformed end-to-end models. At 1,000 nodes, its cost of **72.891** was dramatically superior to RouteFinder's **127.206**.

### Proving the Value of Cooperative Training (RQ3 Ablations)

The paper includes two vital ablation experiments that isolate the source of its performance:

1. **Eliminating History (-History):** Replacing the LSTM with a basic fully connected layer caused immediate degradation. The optimality gap on base CVRP widened sharply from **1.08% to 3.36%**, directly proving that tracking sequential context history is necessary to counter partial observability.
2. **Post-Hoc Splitting Comparison:** The authors took a highly trained end-to-end model (RouteFinder) and applied their DP clustering algorithm to its final outputs *after* the model finished training. This post-hoc adjustment only yielded a marginal reduction in cost (e.g., from **10.499 to 10.498**). This establishes that a model cannot simply be patched with math at the end; **the DP reward must be present during the training reinforcement loop** so the AI learns how to structure sequences specifically designed for optimal mathematical splitting.

gemini prompt for total:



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





