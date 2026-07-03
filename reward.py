import math

def cost(cord1, cord2):
    dist= math.sqrt((cord1[0]- cord2[0])**2+ (cord1[1]- cord2[1])**2)
    return dist

coordinates= [(266, 235), (295, 272), (301, 258), (309, 260), (217, 274), (218, 278), (282, 267), (242, 249), (230, 262), (249, 268), (256, 267), (265, 257), (267, 242), (259, 265), (315, 233), (329, 252), (318, 252), (329, 224), (267, 213), (275, 192), (303, 201), (208, 217),(326, 181), (229, 198) ,(229, 230) ,(229, 262), ,(269, 198), (269, 230), (269, 262) ,(309, 198), (309, 230), (309, 262)] 
q= {0, 125,84,60, 500, 300, 175, 350, 150, 1100, 4100, 225, 300, 250, 500, 150, 100, 250, 120, 600, 500, 175, 75}
pos_inf= math.inf
total_cust= 23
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
        cost= cost+ cost(coordinates[i], next)
        #p[i] = min(p[i], p[t] + cost + c_{a_i, 0})
        min_total_cost_firstI[i]= min(min_total_cost_firstI[i], min_total_cost_firstI[t]+cost+ cost(coordinates[0], coordinates[i]))

        


