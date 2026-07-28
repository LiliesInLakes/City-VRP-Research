"""
RL-based Capacitated Vehicle Routing Problem (CVRP) solver.

Follows the general construction-heuristic RL framework used in
Wang et al., "A Unified Knowledge-Embedded Reinforcement Learning-based
Framework for Generalized CVRPs":
    - An attention-based ENCODER builds embeddings for the depot and all
      customer nodes (using coordinates + demand as node features).
    - An attention-based DECODER autoregressively picks the next node to
      visit, conditioned on the current partial route, remaining vehicle
      capacity, and a graph-level context.
    - Feasibility is enforced by MASKING: a customer is only selectable if
      its demand fits in the vehicle's remaining capacity. If no customer
      fits, the depot is force-selected (this ends the current vehicle's
      trip and starts a new one) -- this is how multiple vehicle routes
      emerge from a single autoregressive sequence.
    - Training uses REINFORCE with a batch-average (POMO-style) baseline,
      since capacities/demands are STATIC and known up front (no real-time
      re-planning), so the whole problem is solved as one episode.

Constraints handled:
    1. Every vehicle route starts and ends at the depot (node 0).
       -> enforced structurally: tour always starts at 0, and a forced
          depot-visit is inserted whenever capacity is exhausted; the
          final tour always ends by appending a return to depot.
    2. Every customer is visited exactly once, by exactly one vehicle.
       -> enforced via the `visited` boolean mask (customers, once
          visited, are permanently masked out).
    3. Capacity constraint, static (not real-time).
       -> enforced via masking: customer j is only selectable while
          demand[j] <= remaining_capacity. Demands are fixed for the
          whole episode (no updates from the environment mid-solve).

Reward:
    R(tour) = - total Euclidean distance of the tour
            (this matches costbydist()-style pairwise Euclidean cost used
             in your DP snippet: sum of edge costs, plus every depot
             departure/return is just another edge in the same tour).

The policy is trained specifically on your problem instance (single-
instance optimization via policy gradient), which is a standard way to
use this kind of architecture when you only care about one CVRP instance
rather than generalizing across many.
"""

import math
import random
import torch
import torch.nn as nn
import torch.nn.functional as F

torch.manual_seed(42)
random.seed(42)

# ----------------------------------------------------------------------
# 1. Problem instance (your data)
# ----------------------------------------------------------------------
# index 0 = depot
coordinates = [
    (266, 235), (295, 272), (301, 258), (309, 260), (217, 274), (218, 278),
    (282, 267), (242, 249), (230, 262), (249, 268), (256, 267), (265, 257),
    (267, 242), (259, 265), (315, 233), (329, 252), (318, 252), (329, 224),
    (267, 213), (275, 192), (303, 201), (208, 217), (326, 181),
]
demands = [
    0, 125, 84, 60, 500, 300, 175, 350, 150, 1100, 4100, 225, 300, 250, 500,
    150, 100, 250, 120, 600, 500, 175, 75,
]
Q = 4500.0  # vehicle capacity

N = len(coordinates)  # 23 (1 depot + 22 customers)
coords = torch.tensor(coordinates, dtype=torch.float32)
demand = torch.tensor(demands, dtype=torch.float32)

assert demand[0] == 0, "Depot demand must be 0"
assert demand[1:].max() <= Q, (
    "A customer demand exceeds vehicle capacity Q -- infeasible instance. "
    "(Note: demand[10]=4100 is very close to Q=4500 -- double-check this value)."
)

# normalize inputs for the network (helps training stability)
coords_min, coords_max = coords.min(0).values, coords.max(0).values
coords_norm = (coords - coords_min) / (coords_max - coords_min + 1e-6)
demand_norm = demand / Q


# ----------------------------------------------------------------------
# 2. Distance / reward utilities
# ----------------------------------------------------------------------
def edge_dist(i, j):
    """Euclidean distance between raw coordinates of node i and node j."""
    a, b = coords[i], coords[j]
    return torch.norm(a - b).item() #calcs euclidean distance bw a and b (torch.norm) and gives python float (.item)


def tour_length(tour):
    """Total distance of a full tour (list of node indices, starts/ends at 0)."""
    return sum(edge_dist(tour[k], tour[k + 1]) for k in range(len(tour) - 1))


def reward_fn(tour):
    """Reward = negative total distance (we want to MINIMIZE distance)."""
    return -tour_length(tour)


def split_into_routes(tour):
    """Cosmetic helper: break the single 0...0 sequence into per-vehicle routes."""
    routes, cur = [], [0] #cur holds single vehicle route, routes holds all the vehicle routes
    for node in tour[1:]: #1 se cuz first is depot
        cur.append(node)
        if node == 0:
            routes.append(cur)
            cur = [0]
    if len(cur) > 1: #if tour doesnt end with zero and some values are left in cur, we still need to add them to routes
        cur.append(0)
        routes.append(cur)
    return routes


# ----------------------------------------------------------------------
# 3. Encoder: attention-based node embeddings
# ----------------------------------------------------------------------
class Encoder(nn.Module):
    def __init__(self, embed_dim=128, n_heads=8, n_layers=3, ff_dim=512):
        super().__init__()
        self.embed_depot = nn.Linear(2, embed_dim)
        self.embed_customer = nn.Linear(3, embed_dim)  # (x, y, demand)
        layer = nn.TransformerEncoderLayer(
            d_model=embed_dim, nhead=n_heads, dim_feedforward=ff_dim,
            batch_first=True,
        )
        self.encoder = nn.TransformerEncoder(layer, num_layers=n_layers)

    def forward(self, coords_norm, demand_norm):
        depot_feat = self.embed_depot(coords_norm[0:1])                 # (1, d)
        cust_feat = self.embed_customer(
            torch.cat([coords_norm[1:], demand_norm[1:].unsqueeze(-1)], dim=-1)
        )                                                                # (n-1, d)
        node_embed = torch.cat([depot_feat, cust_feat], dim=0).unsqueeze(0)  # (1, n, d)
        node_embed = self.encoder(node_embed)
        return node_embed.squeeze(0)  # (n, d)


# ----------------------------------------------------------------------
# 4. Decoder: attention-based node selection, conditioned on remaining
#    capacity and current position (this is what makes it capacity-aware)
# ----------------------------------------------------------------------
class Decoder(nn.Module):
    def __init__(self, embed_dim=128, n_heads=8, tanh_clip=10.0):
        super().__init__()
        self.embed_dim = embed_dim
        self.tanh_clip = tanh_clip
        self.context_proj = nn.Linear(embed_dim * 2 + 1, embed_dim)
        self.k_proj = nn.Linear(embed_dim, embed_dim)
        self.v_proj = nn.Linear(embed_dim, embed_dim)
        self.mha = nn.MultiheadAttention(embed_dim, n_heads, batch_first=True)
        self.final_q = nn.Linear(embed_dim, embed_dim)
        self.final_k = nn.Linear(embed_dim, embed_dim)

    def forward(self, node_embed, graph_embed, cur_embed, remaining_cap_norm, mask):
        # context = [graph summary ; current node ; remaining capacity]
        ctx = torch.cat(
            [graph_embed, cur_embed, remaining_cap_norm.view(1)], dim=-1
        )
        ctx = self.context_proj(ctx).view(1, 1, -1)          # (1,1,d)

        k = self.k_proj(node_embed).unsqueeze(0)              # (1,n,d)
        v = self.v_proj(node_embed).unsqueeze(0)              # (1,n,d)

        glimpse, _ = self.mha(ctx, k, v, key_padding_mask=mask.unsqueeze(0))
        q = self.final_q(glimpse).view(-1)                    # (d,)
        kk = self.final_k(node_embed)                         # (n,d)

        logits = (kk @ q) / math.sqrt(self.embed_dim)
        logits = self.tanh_clip * torch.tanh(logits)
        logits = logits.masked_fill(mask, float("-inf"))
        return logits


# ----------------------------------------------------------------------
# 5. Full policy: encoder + autoregressive decoder with feasibility masking
# ----------------------------------------------------------------------
class CVRPPolicy(nn.Module):
    def __init__(self, embed_dim=128):
        super().__init__()
        self.encoder = Encoder(embed_dim=embed_dim)
        self.decoder = Decoder(embed_dim=embed_dim)

    def forward(self, greedy=False):
        n = N
        node_embed = self.encoder(coords_norm, demand_norm)      # (n, d)
        graph_embed = node_embed.mean(dim=0)

        visited = torch.zeros(n, dtype=torch.bool)
        cur = 0
        remaining_cap = Q
        tour = [0]
        log_probs = []
        n_visited = 0
        num_customers = n - 1

        # hard safety cap on steps to avoid any pathological infinite loop
        max_steps = 4 * num_customers + 5

        for _ in range(max_steps):
            if n_visited == num_customers:
                break

            mask = visited.clone()
            mask[0] = True  # depot not selectable by default (avoid trivial 0->0)
            # --- static capacity constraint: only customers that fit ---
            fits = demand <= remaining_cap
            infeasible = visited | (~fits)
            mask[1:] = infeasible[1:]

            if mask[1:].all():
                # no remaining customer fits current vehicle -> must return
                # to depot to start a new vehicle (this is what creates
                # multiple routes out of one autoregressive sequence)
                mask[0] = False
                mask[1:] = True

            cur_embed = node_embed[cur]
            remaining_cap_norm = torch.tensor(remaining_cap / Q, dtype=torch.float32)
            logits = self.decoder(node_embed, graph_embed, cur_embed,
                                   remaining_cap_norm, mask)
            probs = F.softmax(logits, dim=-1)

            if greedy:
                nxt = int(torch.argmax(probs).item())
            else:
                dist = torch.distributions.Categorical(probs)
                nxt_t = dist.sample()
                log_probs.append(dist.log_prob(nxt_t))
                nxt = int(nxt_t.item())

            if nxt == 0:
                remaining_cap = Q          # new vehicle, full capacity
            else:
                remaining_cap -= float(demand[nxt].item())
                visited[nxt] = True
                n_visited += 1

            tour.append(nxt)
            cur = nxt

        if tour[-1] != 0:
            tour.append(0)  # constraint 1: every route ends at the depot

        return tour, log_probs


# ----------------------------------------------------------------------
# 6. Training loop: REINFORCE with batch-mean baseline
# ----------------------------------------------------------------------
def train(num_epochs=1000, batch_size=64, lr=1e-4, log_every=25):
    policy = CVRPPolicy()
    optimizer = torch.optim.Adam(policy.parameters(), lr=lr)

    best_tour, best_len = None, math.inf

    for epoch in range(1, num_epochs + 1):
        rewards, logp_sums = [], []

        for _ in range(batch_size):
            tour, log_probs = policy(greedy=False)
            length = tour_length(tour)
            rewards.append(-length)
            logp_sums.append(torch.stack(log_probs).sum())

            if length < best_len:
                best_len, best_tour = length, tour

        rewards_t = torch.tensor(rewards, dtype=torch.float32)
        baseline = rewards_t.mean()
        advantage = rewards_t - baseline
        # normalize advantage for stability
        advantage = advantage / (advantage.std() + 1e-8)

        loss = -(torch.stack(logp_sums) * advantage.detach()).mean()

        optimizer.zero_grad()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(policy.parameters(), max_norm=1.0)
        optimizer.step()

        if epoch % log_every == 0 or epoch == 1:
            avg_len = -baseline.item()
            print(f"epoch {epoch:4d} | batch avg length {avg_len:8.2f} "
                  f"| best so far {best_len:8.2f} | loss {loss.item(): .4f}")

    return policy, best_tour, best_len


if __name__ == "__main__":
    policy, best_tour, best_len = train(num_epochs=1000, batch_size=64, lr=1e-4)

    print("\n=== Best solution found ===")
    print("Full sequence :", best_tour)
    print("Total distance:", round(best_len, 2))
    print("\nPer-vehicle routes:")
    for i, r in enumerate(split_into_routes(best_tour), 1):
        load = sum(demand[node].item() for node in r)
        print(f"  Vehicle {i}: {r}  (load={load:.0f}/{int(Q)})")

    # greedy (deterministic) rollout of the trained policy, for comparison
    with torch.no_grad():
        greedy_tour, _ = policy(greedy=True)
    print("\nGreedy rollout distance:", round(tour_length(greedy_tour), 2))
