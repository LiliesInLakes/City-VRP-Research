import math

def cost(cord1, cord2):
    dist= math.sqrt((cord1[0]- cord2[0])**2+ (cord1[1]- cord2[1])**2)
    return dist

coordinates= [(266, 235), (295, 272), (301, 258), (309, 260), (217, 274), (218, 278), (282, 267), (242, 249), (230, 262), (249, 268) 
11 256 267 
12 265 257 
13 267 242 
14 259 265 
15 315 233 
16 329 252 
17 318 252 
18 329 224 
19 267 213 
20 275 192 
21 303 201 
22 208 217 
23 326 181 
24 229 198 
25 229 230 
26 229 262 
27 269 198 
28 269 230 
(269, 262) ,(309, 198), (309, 230), 
(309, 262)] 
q= {0, 125,84,60, 500, 300, 175, 350, 150, 1100, 4100, 225, 300, 250, 500, 150, 100, 250, 120, 600, 500, 175, 75}
pos_inf= math.inf
total_cust= 5
min_total_cost_firstI= [pos_inf]*(total_cust+1)
min_total_cost_firstI[0]=0
Q= 4500
#t is index of customer after which new vehicle will be assigned
for t in range(0, total_cust):
    load= 0
    cost=0
    for i in range(t+1, total_cust+1):
        load= load+ q[i]
        if load>Q:
            break
        cost= cost+ cost(now, next)
        #p[i] = min(p[i], p[t] + cost + c_{a_i, 0})
        min_total_cost_firstI[i]= min(min_total_cost_firstI[i], min_total_cost_firstI[t]+cost+ cost(depot, now))

        


