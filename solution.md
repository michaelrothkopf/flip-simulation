# Solution

Currently in progress, solving Flip 7.

## The Game

The fundamental (probabilistically interesting) principles of Flip 7 are simple:
- Your score is the sum of the values of the cards in your hand.
- If you have two of the same card, your score is $0$.

The cards in the game are numbered from $1$ through $12$. The number on each card is not only its contribution toward your score, but also the amount of that card that exists in the deck.

For example, the card $7$ is worth $7$ points, and appears $7$ times in the deck.

Note that the discard rules are somewhat complicated between rounds, since the deck is only reshuffled when cards run out. I will leave this mechanic out of my initial treatment and focus on a single round. When we move on to multiple rounds, we will assume the deck is shuffled before each round.

## Notation

I'll introduce some simple notation to make things easier.

$V$ is the set of available values, i.e., $\{1, 2, 3, ..., 12 \}$.

$C$ is the multiset of available cards.

$N$ is the total number of cards, whether they are in someone's hand or in the deck.

$N_a$ is the total number of cards of value $a$, whether they are in someone's hand or in the deck.

$N_D$ is the number of cards in the deck.

$N_O$ is the number of cards that are out.

$d_a$ is the number of cards of value $a$ in the deck at any given time.

$o_a$ is the number of cards of value $a$ that are "out" (dealt; i.e., in any player's hand).

$h_a$ is the number of cards of value $a$ that are in the player of concern's hand. This will always be $1$ or $0$, unless the player has already lost the round.

$H$ is the set of cards in the player of concern's hand. This is not a multiset because if it were to become one, the player has lost and has score zero. Each member of the set is the identity (value) of the card. For example, a player holding 1, 3, and 5 would have $H = \{1, 3, 5\}$.

$D$ is the multiset of cards in the deck.

$O$ is the multiset of cards out.

$s$ is the score of the player of concern's current hand.

## Relationships

We can derive the total number of cards to be
$$
N=\sum_{n=1}^{12} N_a
$$
Which is, by the formula for the arithmetic progression,
$$
N=\dfrac{12(12+1)}{2}=78
$$

At the beginning of the game, before any cards have been dealt, $N_D=N=78$, and $N_O = 0$.

Trivially, we also have $N=N_D+N_O$ for a one-round game. Critically, this changes for multiple rounds (see the section about the game) by adding another term for discarded cards to the balance.

By definition of the game, we also have $N_a = a$.

We also define a similar balance for each individual card, $N_a=d_a+o_a=a$.

We define the score $s$ as a function of the cards in the player's hand:
$$
s(H) = \sum_{h\in H} h
$$

## Probability of Busting

The first critical step is identifying the probability of busting.

### Probability of Drawing a Specific Card

First, however, we must identify the probability of drawing a specific card from the deck. We find that
$$
p(a)=\dfrac{d_a}{N_D}
$$
which could be perhaps more usefully expressed in terms of nonderived, tracked variables as that
$$
p(a)=\dfrac{a-o_a}{N-N_O}
$$
using the identities established in the Relationships section.

For convenience, we will rewrite this as a function $p_a: V\rightarrow [0, 1]$, where
$$
p_a(x)=p(x)=\dfrac{d_x}{N_D}
$$

### Probability of Drawing Any Undesirable Card

We now easily expand the probability of drawing any undesirable card given a specific hand $H$.

We find that
$$
p(\text{Bust} | H,O)=\sum_{h\in H}p_a(h)=\sum_{h \in H}\dfrac{d_h}{N_D}
$$

We expand this sum to find that
$$
p(\text{Bust} | H,O)=\dfrac{1}{N_D}\sum_{h \in H}d_h=\dfrac{1}{N_D}\sum_{h \in H}(h-o_h)
$$

With a little rearrangement and by splitting the sum,
$$
(N_D)p(\text{Bust} | H,O)=\sum_{h \in H}h - \sum_{h \in H}o_h=s-\sum_{h \in H}o_h
$$

We can also see that $\sum_{h \in H}o_h$ is equal to the count of the out cards whose values appear in the player of concern's hand.

Our first interesting finding: the probability of busting can be cleanly expressed in terms of the player's score and the count of the out cards whose values appear in the player of concern's hand.

In other words, the risk taken on by drawing an additional card is directly proportional to the difference between the player's hand's score and the total number of out cards of values the player holds.

## Expected Value of Drawing

We now move on to finding the expected value of a new card.

### Expected Value of Any Card

Ignoring losses, the expected value of drawing a card is simply the average value of the card in the deck
$$
\mathbb{E}[\text{Draw Card}]=\dfrac{1}{N_D}\sum_{d \in D}d
$$

Initially,
$$
\mathbb{E}[\text{Draw Card}]_0=\dfrac{1}{N}\sum_{c \in C}c
$$

As we progress through the game, we have
$$
\mathbb{E}[\text{Draw Card}]=\dfrac{1}{N-N_O} \left( \sum_{c \in C}c - \sum_{o \in O}o \right)
$$

By the rules of the game, we know that $\sum_{c \in C}c$ is a constant. Thus, by keeping track of a running total of the score of the cards dealt, the player can easily calculate the expected value of another card.

The value of $\sum_{c \in C}c$ can be easily computed with some reasoning. We know that each card is worth its value and appears as many times as its value, so the total contribution of the cards with value $a$ is $a^2$.

Thus, we find, using the formula for the sum of squares:
$$
\sum_{c \in C}c = 1^2 + 2^2 + 3^2 + \text{...} + 12^2 = \dfrac{(12)(12+1)(2(12)+1)}{6}=650
$$

Note that the expected value of the next card is useful per se, even though it does not account for busting.

### Expected Value of Drawing with a Hand

Consider now the random variable defined by
$$
\Delta := \text{The change in score caused by taking an additional card}.
$$

We find this to be a piecewise random variable:
$$
\Delta = \begin{cases}
    a & \text{if safe card (of value $a$) is drawn} \\
    -s(H) & \text{if duplicate is drawn}
    \end{cases}
$$

These cases naturally lead to
$$
\mathbb{E}[\Delta] = \sum_{a \not \in H} a \dfrac{d_a}{N_D} + \sum_{h \in H} (-s(H)) \dfrac{d_h}{N_D}
$$

We can factor out $N_D$,
$$
\mathbb{E}[\Delta] = \dfrac{\sum_{a \not \in H} (a)d_a + \sum_{h \in H} (-s(H)) d_h}{N_D}
$$

Intuitively, this is
$$
\mathbb{E}[\Delta] = \dfrac{(\text{total value of remaining safe cards}) - (\text{score})(\text{number of bust cards)}}{\text{total number of cards}}
$$

## Single-Round Strategy

We seek to maximize expected value on any given turn.

We may find the condition for taking another card by comparing the expectationn of $\Delta$ to $0$:
$$
\mathbb{E}[\Delta] > 0
$$

With some simplification,
$$
\sum_{a \not \in H} (a)d_a > \sum_{h \in H} (s(H)) d_h
$$

Or, in plain language, the player takes another card if and only if the total value of remaining safe cards is greater than the player's score times the number of bust cards.

### Implementation

To implement this strategy, we need to rewrite the expression in terms of tracked variables.

We have some useful identities:
$$
d_a = N_a - o_a = a - o_a
$$
$$
d_h = N_h - o_h = h - o_h
$$

By substitution,
$$
\sum_{a \not \in H} (a)(a - o_a) > \sum_{h \in H} (s(H))(h - o_h)
$$

Since players can always see their hands, we need only count the cards that are dealt. A total count of each value is enough to determine whether we take another card.

Notice that we do in fact need to keep track of each card invidiually since two cumulative sums will fail to account for changes in which card is in each player's hand.

## Multi-Round Strategy

The game, however, is not a single round. A successful flip means that you have the option to continue flipping and improving your score.

Because this process depends only on the current state and has a guaranteed finite termination, we can use Markovian analysis to solve the multi-round problem.

### Definitions

Instead of tracking our change in score over a round $\Delta$, we track our overall round score $S$. 

At any point in time, we have the state
$$
X := (H, \mathbf{d})
$$
where $H$ is the set of cards in the player's hand, and $\mathbf{d}=(d_1, d_2, ..., d_{12})$ is the remaining number of cards of each value in the deck.

We define the maximum expected final score obtainable from this point (state) forward as the function $V(H, \mathbf{d})$.

### Actions

The option to stop guarantees that our maximum expected final score is, from this point forward, at least our current score:
$$
V(H, \mathbf{d}) \geq s(H)
$$

The option to draw introduces two further cases.

If we bust, our payoff is immediately $0$.

If we draw a safe card $a \not \in H$, we get the state
$$
X' = (H \cup \{a\}, \mathbf{d}')
$$
and the new expected payoff
$$
V(H \cup \{a\}, \mathbf{d}')
$$

### Value of Drawing Card

Now, we may define the value of drawing a new card for all future rounds in terms of $V$.

The busting outcome contributes
$$
P(\text{Bust}) \cdot 0 = 0
$$

Thus, we ignore its term in the expected value of drawing a card. This is not problematic here because we are considering a fundamentally different random variable which only depends on our final score.

We write
$$
D(H, \mathbf{d}) = \sum_{a \not \in H} \dfrac{d_a}{N_d} \cdot V(H \cup \{a\}, \mathbf{d}')
$$

### Optimal Choice

The optimal choice is simply the maximum of the two expectations:
$$
V(H, \mathbf{d}) = \max(s(H), D(H, \mathbf{d}))
$$


If we take a one-round approximation, we arrive at:
$$
V(H \cup \{a\}, \mathbf{d}') \approx s(H) + a
$$
$$
D(H, \mathbf{d}) = \sum_{a \not \in H} \dfrac{d_a}{N_d} \cdot (s(H) + a)
$$
which is, when considering the change in score, equivalent to our single-round strategy:
$$
D(H, \mathbf{d}) - \text{contribution from $s(H)$} = \mathbb{E}[\Delta]
$$

### Deterministic Solution

To find a deterministic solution, we need to use dynamic programming.

We will store the value of each state in a table and reference the table to find the optimal decision for a given situation.

We devise an algorithm using memoization to compute the value of a specific state:
1. If we already stored this state, return the stored value
2. Compute the total value of drawing by looping over each safe card:
    1. Compute the probability of drawing that safe card
    2. Compute the value of the resulting state recursively
    3. Multiply that state by the probability of drawing that card
    4. Add the contribution from that card to the total
3. Take the maximum of the drawing value and our current score; this is our value
4. Store and return our value

Using this algorithm, we can compute the optimal decision table. However, we must consider the size of this table before attempting to compute it.

The number of possible hands is $2^{12} = 4096$, since a hand is equivalent to a set of $12$ binary digits.

The number of possible digit vectors, however, is far larger. Since each value $d_a$ can range from $0$ through $a$ states, we have $a+1$ possible states for each value.

Thus, the number of possible digit vectors is
$$
\prod_{a=1}^{12}(a+1) = 13!
$$
Thus, the total number of states is $2^{12} \cdot 13!$.

We then compute the size of each possible state entry.

The hand can be represented by $12$ binary bits, as mentioned previously.

The vector $\mathbf{d}$ can be represented using $1$ bits for $\{1\}$, $2$ bits for $\{2, 3\}$, $3$ bits for $\{4, 5, 6, 7\}$, and $4$ bits for $\{8, 9\}$. Thus, the vector $\mathbf{d}$ requires $1 \cdot 2 + 2 \cdot 2 + 3 \cdot 4 + 4 \cdot 2 = 38$.

The value of each state is upper-bounded by the maximum possible score, which is equal to the sum of the digits from $1$ through $12$, or $\dfrac{12(12 + 1)}{2} = 78$. Thus, we need $7$ bits to represent the value of each state, if we round to the nearest integer, which we will do for compactness.

Thus, a conservative estimate for the size of each entry is $12 + 26 + 7 = 57$ bits per entry. Thus, to compute all states, we would need $57 \cdot 2^{12} \cdot 13! = 1,453,835,000,217,600$ bits, or about $181 \text{ TB}$ of storage.

That said, dynamic programming would not consider all states. It would only store reachable states in the memo. However, this would likely still be too large and computationally intensive to compute with the resources I have available. To manageably incorporate this idea, one of my agents will consider increasingly deep approximations of this table.

