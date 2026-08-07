#### What's 'Loos Functions'?

TLDR; they help you decide how far away you are from the goal. The goal is to minimize the loss to get the best performance.
There are many functions out there, picking the below for (Simplicity & Most used)

![Residual Error Function](../assets/loss_fun_residual_err.png)

**BEST** when the output is measured value & distance meters 'numbers'.

---

![Cross Entropy](../assets/loss_fun_cross_entropy.png)

**BEST** when the output is choice among categories. This one's used in LLMs pre-training phase because it supports multi output probabilities:

---

#### Extra help to choose?

> Below image is ripped off from the great (@JustinAngle)'s [slides](https://docs.google.com/spreadsheets/d/19KIk2dVpwrA57ImTjr24WM5rgRYOzn5elC7obu_l-jU/edit?gid=0#gid=0)

![](../assets/loss_fun_select.png)

- [10 Most Common Regression & Classification Loss Functions](https://www.dailydoseofds.com/p/10-most-common-regression-and-classification-loss-functions/)
