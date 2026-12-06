# Act II · Privacy Amplification by Decentralization · spoken script (5 min)

Cyffers & Bellet, AISTATS 2022. Slides `slides/02c0` to `slides/02c9`.
`[click]` = one click in PowerPoint. Timings are indicative.

---

## Slide "II", then "Between blind trust and paranoia" (30 s)

We want privacy, as my teammates reminded us. Except that all of this relies on a central coordinator. Central DP asks us to trust this coordinator, and that is a bit much.
[click] Local DP assumes a malicious observer is watching everything, all the time. That is paranoia: each user hides on their own, and it costs a factor √n in noise.
[click] We need something in between, that keeps privacy without losing all the efficiency.
[click] That is decentralization.

## "The model: one token walks through the users" (45 s)

First, how it works. This is the most important part: everything else follows from it.
Each user holds a private dataset, D_u.
[click] The users pass a token τ around, and only the current holder sees its value.
[click] When user u receives the token for the k-th time, it computes a contribution x_u^k and adds it to τ. This x depends on its data, on τ and on k, and it is necessarily random: we do not want to give information away to the others.

## "Network DP" (30 s)

Network DP is the following guarantee: what a user v sees, that is, the values of the token it receives,
[click] depends very little on the data of another user u. In other words, v can infer almost nothing about u.
[click] If v saw every message, this would be exactly Local DP. Here each user sees much less, so we can do better.

## "The ring" (45 s)

First case: a ring. Each user receives the token, adds its value and passes it on.
Problem: the token starts at zero, so user 2 reads exactly what user 1 added.
[click] So we add noise with standard deviation σ right at the start.
[click] Then we add σ again before user 1 gets the token back, and so on every n − 1 steps. Between two of its visits, every user always sees fresh noise.
[click] After K turns, the total noise is about √K·σ, against √(Kn)·σ in Local DP. That is √n times less: the level of Central DP, without a coordinator.

## "Limit of the ring: collusions" (40 s)

But the ring is fragile against collusions, when several users pool what they see. The two neighbours of u see the token just before and just after it: without noise at u, the difference gives exactly x_u.
[click] We could spread the noise, σ/√n at each user, but then u is only hidden by its own share: far too little.
[click] We would need the full σ at every step, and we are back to the noise of Local DP. So what we want is c-network DP: network DP against any coalition of at most c users.

## "The complete graph" (50 s)

So we move to the complete graph, closer to a real network. The token holder adds its contribution, with the same noise as in Local DP, then sends the token to a user drawn at random. Nobody knows where the token comes from or where it goes.
[click] That is where privacy comes from: between two visits to v, about n noisy contributions have been mixed, and v does not even know whether u is one of them.
[click] And c colluders behave like a single node visited with probability c/n: the system resists collusions.
[click] The theorem: with the same noise, ε is divided by √n compared to Local DP. In other words, for the same privacy, we can use √n times less noise.

## "Proof idea for the complete graph" (30 s, five sentences)

We fix an observer v and a target u, and use Chernoff to bound the number of visits of the token to v, which is about T/n.
[click] We cut the walk into cycles between two visits to v: only the first visit after u's contribution matters, and we cap the cycles at n steps.
[click] In a cycle of length m, v sees a sum of m noisy contributions, and u is in it only with probability about m/n: this is amplification by subsampling.
Together, these two effects limit the loss to 3ε/√n per cycle, whatever its length.
[click] We compose over all cycles with advanced composition, and we get the theorem.

## "Results I: real summation" (25 s)

For the sum, we compare the privacy loss in Network DP, in green, and in Local DP, in blue, with the same local noise.
[click] The theoretical bound beats Local DP from 20 users on, and the gap grows with n.
[click] On real simulated walks, it is even better: with 400 users, about 60 times less loss.

## "Results II: private SGD" (35 s)

In machine learning: a logistic regression split across 2,000 users, with the same privacy budget for all three methods.
[click] Network DP, in green, almost matches centralized SGD, in red, which assumes a trusted curator. At ε = 1, Local DP-SGD diverges: its accuracy stays around 0.5, while Network DP climbs to about 0.8.
[click] SGD gets its own theorem: the token is the model, each gradient depends on τ, so it is no longer a sum. The proof uses amplification by iteration: each later noisy step blurs u's contribution, and we gain a factor ln n/√n. Almost the utility of the centralized setting, with no one to trust.
Ivann will now generalize all of this to gossip with Muffliato.
