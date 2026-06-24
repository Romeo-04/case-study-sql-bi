# Marketplace Operations Analytics

* ## Stage 1 (Analytics Stakeholder Questions): *
### For this stage, I utilized the framework: Decision, Information Gap, Question and the "So that". Decision is what must the stakeholder needs to specifically address as a problem. Information Gap will be the information that doesn't explicitly exist but the information we need to get using data analytics. The question is the specific question we will answer through data analytics that will directly solve the problem. And the "So that" is the action to be done by the stakeholder after getting the answer to the problem.

1. ### The VP needs to decide which locations the addition of logistic partners would be valuable or if certain logistic partners need to have their contract cut off. They don't know if the delivery delays exists randomly or occurs in a specific location and if the delays are worse over time. How does each of the sellers perform in comparison of their actualy delivery time to the estimated delivery time monthly and which locations frequently receives the widest delay? So that the VP can know which sellers need renegotiation with their contract and which locations needs addition of logistics partner.

2. ### The VP needs to identify which sellers need to be let go based on the reviews provided by the customers. They don't know which sellers causes the reviews to be bombed. How does mean of the overall seller performance change over time quarterly and which sellers underperforms in comparison to the overall mean by a large gap in every quarter? So that the VP can cut the contract between sellers who perform worse over time and sellers that didnt perform at the same level as other in general, to not hurt retainment of customers. 

3. ### The VP needs to know which customers have irregular pattern in payments to flag them for the department that handles the payment and if there is a specific location where the payment pattern is inconsistent. They don't know specifically which customers should be flagged based on the payments done and if location is a matter to consider in flagging them. How is the performance of each customer across the installments done (if they were able to pay on the deadline or not) and check if those customers with inconsistent payment are distributed evenly or is focused only on a specific place? So that the VP can converse with the department needed to resolve the possible geological issue and to flag those customers with inconsistent payment patterns.

4. ### The VP needs to know which product has the highest demand but has low customer satisfaction based on reviews. They don't know which products has high demands yet have low customer satisfaction. How does the number of orders per product increase yearly and how does each mean of the customer satisfaction of the product compare to the overall mean? So that the VP will know which products needs attention in terms of quality to prevent customer churn.

*## Stage 2 (Dataset Properties): *

## Entity-Relationship Diagram of the Olist Dataset
![Entity-Relationship Diagram](olist_er_diagram.png)

## Grains (Granularity per dataset)
### It is just identifying how will each dataset determine it uniqueness. More on finding the primary key.

### Order Dataset
#### one order placed by one customer

### Order Items Dataset
#### one product per order placed

### Payments Dataset
#### a payment sequence per each order

### Products Dataset
#### one product per row

### Order Reviews Dataset
#### One review per record

### Sellers Dataset
#### One seller per row

### Customers Dataset
#### One customer per row

### 

### Dataset Findings/Observation:
1.) #### The customers dataset contains two id per customer. Based from analyzing the duplicates using pandas, I have reached to the conclusion that the customer_unique_id is the correct identifier for customers dataset.



