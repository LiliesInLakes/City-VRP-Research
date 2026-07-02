import math

pos_inf= math.inf
total_cust= 5
min_total_cost_firstI= [pos_inf]*(total_cust+1)
min_total_cost_firstI[0]=0
#t is index of customer after which new vehicle will be assigned
for t in range(0, total_cust):
    load= 0
    cost=0
    for i in range(t+1, total_cust+1):
        load= load+ q[ai]
        if load>Q or prec :
            break
        cost= cost+ cost_next_from_now
        #p[i] = min(p[i], p[t] + cost + c_{a_i, 0})
        min_total_cost_firstI[i]= min(min_total_cost_firstI[i], min_total_cost_firstI[t]+cost+ cost_now_to_depot)

        


