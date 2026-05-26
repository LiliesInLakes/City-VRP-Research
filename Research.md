Research



Central warehouse- how to route so that all the orders are delivered so that costs are minimised. And utilise all the vehicles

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

Traditional Rl: the strategy is stored in a lookup table (q table). Works well when state and actions are limited
Deep rl- instead of lookup table, deep neural network is used. Instead of looking up an 		exact state in a table, the agent passes the massive state into a neural network.
	The neural network acts as a non-linear function approximator, mapping that high-	dimensional state to a predicted reward or action probability.
Rl- computers learn through trial and error. Model interacts with world. Less rigid than supervised cuz doesn’t need data. But more expensive
Supervised learning- computers learn from human generated examples.

Agent- decision maker living in environment.
State- info about environmental or agent or both
Agent executes actions which will give rewards.
State passed through policy to decide action.
Rl used a lot in games, stock, llms to solve maths, 
Methods on how the agent will learn::
Value based- agent learns a function to evaluate actions to decide what to do.
	Given state and action, what the final reward will be.
	calculates for each stage.
	types: q learning and dqn.
Policy based- function to select actions
	given state, what action to do.
	will give probability.
	doesn’t calculate state for each stage.
	eg: reinforce
Hybrid:
	eg: Actor -Critic, PPO
	in actor critic: actor handles policy (policy based) and critic evaluates how good the 	state is(value based).
	
Reinforcement learning through human feedback or agentic ai driven
Agent observes env->chooses action->reviews feedback indicators->tweaks decision making framework.
Multi agent rl: multiple agents in the env. To one agent, all the the other agents are part of the environment. So their actions change the environment.
	types of MARL:
		cooperative, competitive and mixed (individual goals may align or clash 											depending on situation)
Types based on where we get data:
	model free rl: doesn’t understand env (how it works). Only focuses on actions. 					Learns by trial and error.
				value based, policy and hybrid are model free.
	model based: understands environment and uses this to predict the state and 					rewards before even choosing action.
	
ma’am’s abstract
evrp: cvrp + limited charging spots, limited battery so shorter distances, strategic routes for charging. 
capacited evrp: capacity constraints.
				traditionally: break into upper and lower level and solve. Issue: what type of solution for upper level will go to lower one?our way: step 1: we put it into z3 solver which is Microsoft built which gives math soln. We saw 10 customer nodes tak sahi hai.
		step 2: genetic algorithm- we did customer sequencing and charging station choosing simultaneously. 
GVRP: battery capacity and battery consumption rate but unlimited cargo. 
VNS: it is a framework that escapes local solutions and finds global minima.

WHAT IS SUBTOUR ELIMINATION? MATHS PART IN Z3, SIMMULATING ANNEALING vs VNS
Similar problems:
permutation-based local search operators, perturbation mechanism (source : Variable Neighborhood Search for the Electric Vehicle Routing Problem
In local: 2511.09570v1.pdf)CAN TRY AND SEE COMPUTER NETWROKING, INTERNET, GOOGLE OR TOOLS, email routing also has split deliveryGOOGLE OR TOOLhttps://developers.google.com/optimization/routing/vrpPAPERS::
Reinforcement Learning for Solving the Vehicle Routing Problem (Nazari et al., 2018).https://arxiv.org/pdf/1802.04240
policy gradient algorithm to optimize its parameters
Split delivery: completing one customer’s order from different warehouses or on different dates. Markov Decision Processsummary: instead of doing sequence by sequence( feeding the entire map after any change) they feed the static variables once- where to deliver, and keep updating the dynamic variables. After a play’s req is fulfilled, it is masked. By maths. RL by rewards for shorter routes and punish for more fuel or distance. 