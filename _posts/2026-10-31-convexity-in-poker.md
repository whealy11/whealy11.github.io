---
layout: default
title: "Polarized Betting Ranges Through the Lens of Convexity"
description: |
  This aims to connect concepts from poker theory to convexity, explicitly solving certain toy examples using simple linear programs.

  P.S. I host a private $5/$10/(strongly encouraged $20 straddle) game in Manhattan. If you're intrested in playing please email me. Pros are welcome as long as they are good vibes :)
category: technical
image: /assets/images/convexity-in-poker/thumbnail.jpg
permalink: /writing/convexity-in-poker/
---

# Polarized Betting Ranges Through the Lens of Convexity

**Will Healy**

## Introduction
The landscape of poker has changed drastically in the last decade. The game is much more quantitative now, especially online. But even live pros and semi-pros would now be able to give coherent explanations to once-niche concepts like minimum defense frequency. To be one of the best players it means spending your time studying specific spots with a solver, and building intuition on why a solver recommends a specific distribution over actions, with the goal of being able to later reason about similar spots. The goal of this piece is to provide mathematically sound explanations for why solvers behave the way they do in certain situations. It does this through toy examples, and thus applying these concepts to make an actual decision at the poker table will take some work. However, even if they don't let you find some heroic river bluff next time you're playing, I think the concepts are quite interesting.

Let's start with some framing. Poker is a zero sum game of imperfect information. This means that in a no-rake environment, the sum of money that the table starts with minus the sum of money that the table ends with is zero. The imperfect information part refers to the fact that there are things which you don't know, for example other players' hole cards and the cards which will come on future streets.

A poker strategy can be modeled as a deterministic function $f$ whose domain is the information a player could have accumulated in any given scenario and the output is a probability distribution over the legal actions available to them. To execute this strategy in a game, one would simply sample from this multinomial of legal actions to choose the action they play in their game. Thus, developing a good poker strategy essentially means learning a good function $f$.

Here a *good* function $f$ should be considered the one with a high expected return. Thus the *best* function $f^\*$ should be considered the one with the highest expected return. 

## Simplified Poker Scenarios

The toy examples in this piece will assume river play in a heads up setting, where hero is in position and checked to, and must go all in or check. Villain's next decision ends the action no matter what in this setting, and thus it is easiest to model. For a multi-street setting, the expected value of a policy at a given decision depends on what they would do in a future position. For example floating the turn may be a good idea in some scenarios, but not if your policy never bluffs rivers. This is obviously much more difficult to model.

I also want to point out that calling $f$ deterministic and stating it's optimal for every single situation does not mean that we will not be *balanced*, a term thrown around a lot in poker. It simply means that $f$ itself encodes the balanced distribution, and that the sampling which is done to actually choose an action is where the balance comes from.

## Toy  Example 1

Imagine we are heads up on the river, there are 100 dollars in the pot, and our opponent checks to us. Let's also imagine that we only have 100 more dollars in our stack, our opponent has at least 100 dollars, and that we are committed to either going all in or checking. If we bet, our opponent will only have two options: call or fold. Further, let's assume that before looking at our cards there is a 50 % chance that we have a strong hand, a 50 % chance that we have a weak hand, and we know that our opponent has a middling hand: one that beats our weak hand but loses to our strong hand. Our strategy will then be defined as a vector:

$$
x \in [0, 1]^2
$$

where the first element is the frequency with which we are going to bet when we have a strong hand and the second element is the frequency which we are going to bet when we have a weak hand. Let's denote this strategy as $x = [p_v, p_b]$, where the $v$ is for value bet and the $b$ is for bluff.

Now let's consider our opponent's optimal strategy. Their strategy should maximize their expected profit. When we check, they don't do anything. When we bet, they have two options: call or fold. Thus their strategy's domain is a single element. They simply need to decide whether to call or fold when we bet. We can also assume that they know our strategy, since over time they will be able to learn these frequencies by observation anyway. If we consider money in the pot to be no-one's money at this point, their expected value of always folding when we bet is:

$$
R_f = (1 - p_b) * (0.5) * 100
$$

The $(1 - p_b) * (0.5)$ term is the probability that we have a weak hand and decided to check. The 100 refers to the size of the pot that they would win. This is the only scenario which they would win the pot, since when we bet with either a strong hand or weak hand they will fold and thus win nothing, and when we check with a strong hand they will also lose and win nothing. If they choose to call, their expected value is:

$$
R_c = (p_b) * (0.5) * 200 - (p_v)(0.5) * 100 + (1 - p_b) * (0.5) * 100
$$

The first term comes from winning the 100 already in the pot plus the additional 100 that we used to bluff and the second term comes from calling our 100 dollar value bet with a losing hand. The last term comes from the scenario where we check with a weak hand and they win the 100 in the pot.

Since we can assume that this opponent knows $p_v$ and $p_b$, then they will simply choose to always call if $R_c > R_f$ and fold otherwise. So, their expected value would be $max(R_c, R_f)$. Since poker is a zero sum game and thus every dollar that they are expected to lose becomes a dollar we are expected to gain, we want to minimize their expected return. Thus, our optimization problem when choosing $p_b$ and $p_v$ is:

$$
min_{p_v, p_b}max((1 - p_b) * (0.5) * 100, (p_b) * (0.5) * 200 - (p_v)(0.5) * 100)
$$

There's a common trick in optimization which is that if we have an optimization problem of the form:

$$
min_x(max(f_1(x), f_2(x)))
$$

we know that it is equivalent to:

$$
\begin{aligned}
min_{x, v} v\\
\end{aligned}
$$

Subject to

$$
\begin{aligned}
v \geq f_1(x) \\
v \geq f_2(x)
\end{aligned}
$$

So we can rewrite this as:

$$
\begin{aligned}
min_{p_v, p_b, v} v\\
\end{aligned}
$$

Subject to

$$
\begin{aligned}
v &\geq 50(1 - p_b) \\
v &\geq 100 p_b - 50p_v \\
p_b &\geq 0 \\
p_b &\leq 1 \\
p_v &\geq 0 \\
p_v &\leq 1 \\
\end{aligned}
$$

This is a linear program since both the objective and constraints are linear. If you plug this into a solver, you get the following:

Problem:

<img src="/assets/images/convexity-in-poker/toy-example-1-code.jpg" alt="CVXPY code for toy example 1">

Solution:

<img src="/assets/images/convexity-in-poker/toy-example-1-table.jpg" alt="Solver output table for toy example 1">

This tells us that when you have a weak hand you should bet $50\%$ of the time and when you have a strong hand you should bet $100\%$ of the time. So, in total we will bet $\frac{150}{200} = 75\%$ of the time. Let's think about how our opponent should react when we bet. If they always call, then $\frac{100}{200} = 50\%$ of the time they will lose the 100 dollars that they used to make the middle. But $\frac{50}{200} = 25\%$ of the time they will win the 100 which we bet plus the 100 which was already in the pot. Additionally, when we give up with a bad hand, which happens $\frac{50}{200} = 25\%$ of the time, they will win the 100 dollars in the pot. So, their expected reward from the calling strategy is 0.25 * 200 - 0.5 * 100 + 0.25 * 100 = 25.

If they choose to always fold, then their expected payoff comes only from the $\frac{1}{4}$ of the time that we choose not to bet. The rest of the time they lose no more money. So, the expected reward is simply 0.25 * 100 = 25.


This means that their *equity* in the current 100 dollar pot is currently worth 25 dollars. It's also worth noting that by optimizing our betting frequency, we have made them indifferent to calling and folding.

## A Slightly More Complicated Scenario

 Let's now consider the following example where it is checked to us and we have a hand strength of either 1, 3, or 5, all with probability of $\frac{1}{3}$. Let's also suppose that our opponent who checked to us has a hand with strength either 2 or 4, both with probability of $\frac{1}{2}$. We once again have 100 dollars in our stack and there are 100 dollars in the pot. We want to find an optimal strategy $\in [0, 1]^3 = [p_1, p_3, p_5]$, where $p_i$ is the probability we bet when we have hand strength i. Similarly, our opponent needs to decide when they will call and when they will fold with each hand. There are 6 possible combinations of hands, each with probability of $\frac{1}{6}$:

$$
\begin{aligned}
(1, 2) \\
(1, 4) \\
(3, 2) \\
(3, 4) \\
(5, 2) \\
(5, 4) \\
\end{aligned}
$$

Once again let's consider the opponent's options assuming they know our strategy. If they have a hand with strength 2, then their expected payoff of calling would be:

$$
R_{2, c} = p_1 * \frac{1}{3} * 200 + (1 - p_1) * \frac{1}{3} * 100 - p_3 * \frac{1}{3} * 100 - p_5 * \frac{1}{3} * 100
$$

The first two terms come from the case where we have a hand with strength 1, the third term comes from when we bet with hand strength 3, and the last term comes from when we bet with hand strength 5. When we check with hand strength 3 or 5 the opponent loses nothing.

If they have a hand with strength 2, then their expected payoff of folding would be:

$$
R_{2, f} = (1 - p_1) * \frac{1}{3} * 100
$$

That is, they only win when we check with hand strength 1.

If they have a hand with strength 4, then their expected payoff of calling would be:

$$
R_{4, c} = p_1 * \frac{1}{3} * 200 + (1 - p_1) * \frac{1}{3} * 100 + p_3 * \frac{1}{3} * 200 + (1-p_3) * \frac{1}{3} * 100 - p_5 * \frac{1}{3} * 100
$$

The first four terms come from when we have hand strength 1 or 3, and the last term comes from losing money when we bet with hand strength 5.

If they have a hand with strength 4, then their expected payoff of folding would be:

$$
R_{4, f} = (1 - p_1) * \frac{1}{3} * 100 + (1-p_3) * \frac{1}{3} * 100
$$

So, our opponent's expected payout under optimal play when they have hand strength 2 is equal to $max(R_{2, f}, R_{2, c})$ and their expected payout under optimal play when they have hand strength 4 is $max(R_{4, f}, R_{4, c})$.

Since our opponent will have hand strength 2 and hand strength 4 with equal probability, we basically want to minimize the sum of maximums. Specifically, we want to solve:

$$
min_{p_1, p_2, p_3}(\frac{1}{2}max(R_{4, f}, R_{4, c}) + \frac{1}{2}max(R_{2, f}, R_{2, c}))
$$

The $\frac{1}{2}$ can trivially be dropped without changing the solution. Using the trick from above, we can reformulate this as:

$$
min_{p_1, p_3, p_5, v, u} v + u
$$

subject to:

$$
\begin{aligned}
v \geq R_{2, f} \\
v \geq R_{2, c} \\
u \geq R_{4, f} \\
u \geq R_{4, c} \\
p_1 \geq 0 \\
p_1 \leq 1 \\
p_3 \geq 0 \\
p_3 \leq 1 \\
p_5 \geq 0 \\
p_5 \leq 1 \\
\end{aligned}
$$

Once again, we can plug this into a LP solver and compute the optimum:

Code:

<img src="/assets/images/convexity-in-poker/toy-example-2-code.jpg" alt="CVXPY code for toy example 2">

Output:

<img src="/assets/images/convexity-in-poker/toy-example-2-table.jpg" alt="Solver output table for toy example 2">

Notice the results here. The optimal solution is to never bet with hand strength 3, sometimes bet with hand strength 1, and always bet with hand strength 5. This is *polar*. It means that we're betting with our best and our worst hands.

## A More General Result About Convexity

Instead of fixing the various hand strengths to numbers between 1 and 5, what if we instead allowed them to be any continuous value between 0 and 1. Let's also assume that the hand strength of each player is drawn uniformly on the interval from 0 to 1. This uniformity isn't necessary, but it makes the math easier. Our strategy could be defined as a function $b(x)$ where $x \in [0, 1]$ is our hand strength and $b(x)$ is the probability that we bet (once again, assume we have a pot sized bet behind and the action is on us). The opponent would have a function $c(x)$ which is the probability that they call given that we bet and they have hand strength $x$. Let's define an *advantage* function which calculates the delta in expected value from betting and checking. Specifically, we can define it as:

$$
A(x) = E[\text{betting with hand strength } x] - E[\text{checking with hand strength } x]
$$

Decomposing each of these two components, we can see that when we bet, we make money if the opponent folds or if they call with a worse hand, and we lose money when they call with a better hand. Rigorously:

$$
E[\text{betting with hand strength } x] = \int_0^x c(x) * 200 + \int_x^1 c(x) * -100 + \int_0^1 (1 - c(x)) 100
$$

The first term is the probability that they call with a worse hand times the amount of money we'd win in this scenario, the second term is the probability that they call with a better hand times the money we'd lose in this scenario, and the last term is the probability that they fold times the amount of money that we'd win.

When we check, we win 100 if the opponent has a worse hand and win 0 otherwise. Rigorously:

$$
E[\text{checking with hand strength } x] = \int_0^x 100 = x * 100
$$

So, we end up with our advantage function $A$ as:

$$
\begin{aligned}
A(x)&= E[\text{betting with hand strength } x] - E[\text{checking with hand strength } x] \\
&= (\int_0^x c(x) * 200 + \int_x^1 c(x) * -100 + \int_0^1 (1 - c(x)) 100) - (100x)\\
\end{aligned}
$$

Let's differentiate this with respect to $x$. The first derivative, $A'(x)$, is simple since most of the terms are just integrals anyway:

$$
A'(x) = c(x) * 200 - c(x) * -100 - (100)
$$

This came from following rules for differnetiating definite integrals with variable bounds. When the variable is the upper bound the integrand is simply the derivative. When the variable is the lower bound you simply negate the integrand to get the derivative. When both bounds are constants, the value is a constant and thus it's derivaitve is 0. The last term comes from the derivative of $100x$ with respect to x.

Now let's claculate $A''(x)$:

$$
A''(x) = c'(x) * 200 + c'(x) * 100 = 300 c'(x)
$$

This tells us the following: if $c'(x) \geq 0$ for all x, then the second derivative of the advantage function is non-negative. In other words, if the opponent's calling frequencies are monotonically increasing with hand strength, then the advantage function is convex! We should be betting whenever the advantage function is positive and checking whenever the advantage function is negative. Thus, if we imagine plotting our advantage function we'd see something like:

<img src="/assets/images/convexity-in-poker/advantage-function.png" alt="Advantage function A(x) versus hand strength">

The intervals for which $A(x) > 0$ are the intervals where we should bet. Since the advantage function is convex, this can exist only in two places: the beginning and end of the interval. In other words, the convexity of the advantage function perfectly explains the polarity observed in solvers.

From a poker perspective this is very intuitive. In general there's not a great reason to bet middling hands on the river. Your opponent will fold many hands you beat and call with many hands that you lose to. There's a clear incentive to bet strong hands, since almost anything your opponent calls with will lose to you. However, if you only bet with strong hands then your opponent could start to just fold a lot since they know you always have it. If they start folding a lot, you'll realize that you could sneak in some weak hands which would otherwise surely lose and they'll continue folding. But once your opponent realizes this, then they will realize that the need to sometimes fold and sometimes call, leading to these balances that we see. This is intuitive. The convexity argument is rigorous. I think both are interesting.

## What about when c(x) isn't differentiable?

We implicitly assumed that $c(x)$ was differentiable above. This isn't really fair. For example what if the calling strategy was just a linear decision boundary. For example they always called if their hand strength was greater than 0.5. This is perfeclty reasonable (and actually optimal in this case). Showing that a function's derivative is non-decreasing suffices to prove it is convex. Above we got to:

$$
A'(x) = c(x) * 200 - c(x) * -100 - (100) = 300 c(x) - 100
$$

without assuming anything about the differentiability of $c$. If $c(x)$ is monotonically non-decreasing, then of course $300c(x) - 100$ is also non-decreasing since neither the coefficient of 300 or the added constant of -100 change the sign of the slope. So, regardless of the differentiability of $c$ we have it that $A$ is convex as long as $c$ is monotonically non-decreasing.

## Conclusion

There are a lot more interesting results here. This merely scratches the surface. There are interesting relationships between calling frequenceis and the dual variables which the LP solver outputs when solving for optimal betting frequencies, too. The primary result of this piece was that for a caller with a monotonically increasing calling frequency, the advantage function is always convex. The convexity of the advantage function is what explains polarity in optimal poker play. I hope you enjoyed. Feel free to reach out at healy.ws1@gmail.com if you have any questions or if I made any mistakes.