import math


#



def costbydist(cord1, cord2):
    dist= math.sqrt((cord1[0]- cord2[0])**2+ (cord1[1]- cord2[1])**2)
    return dist

seq= [15, 10, 9, 17, 16, 13, 21, 5, 11, 7, 3, 22, 18, 14, 0, 4, 1, 19, 8, 2, 12, 6, 20]

coordinates= [(266, 235), (295, 272), (301, 258), (309, 260), (217, 274), (218, 278), (282, 267), (242, 249), (230, 262), (249, 268), (256, 267), (265, 257), (267, 242), (259, 265), (315, 233), (329, 252), (318, 252), (329, 224), (267, 213), (275, 192), (303, 201), (208, 217),(326, 181)] 
# charging stations location , (229, 198) ,(229, 230) ,(229, 262), (269, 198), (269, 230), (269, 262) ,(309, 198), (309, 230), (309, 262)
q= [0, 125,84,60, 500, 300, 175, 350, 150, 1100, 4100, 225, 300, 250, 500, 150, 100, 250, 120, 600, 500, 175, 75]
pos_inf= math.inf
total_cust= 23
min_total_cost_firstI= [pos_inf]*(total_cust+1)
min_total_cost_firstI[0]=0
Q= 4500
#t is index of customer after which new vehicle will be assigned
for t in range(0, total_cust-1):
    load= 0
    cost=0
    for i in range(t+1, total_cust):
        load= load+ q[seq[i]]
        if load>Q:
            break
        if i==t+1:
            cost+= costbydist(coordinates[0], coordinates[seq[i]])
        else:
            cost= cost+ costbydist(coordinates[seq[i]], coordinates[seq[i-1]])
        #p[i] = min(p[i], p[t] + cost + c_{a_i, 0})
        min_total_cost_firstI[i]= min(min_total_cost_firstI[i], min_total_cost_firstI[t]+cost+ costbydist(coordinates[0], coordinates[seq[i]]))

        
print(min_total_cost_firstI)
# print(f"-------------------{min_total_cost_firstI[20]}")

