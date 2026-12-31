---
title: "Scale-Aware Dynamics-Invariant Quadrotor Control"
date: 2025-10-19
tier: "featured"
status: "published"
venue: "IEEE/RSJ IROS 2025"
role: "First Author"
metrics: "30 g – 2.1 kg · +85% vs DRL baselines · 200+ flights · <0.05 m RMSE"
description: "A single scale-aware deep RL policy that controls quadrotors across a 70× mass range with zero retuning."
hero:
  image: "hero.png"
  youtube: "uZMfvKfr6Lg"
  alt: "Long-exposure flight trajectory tracking for dynamics-invariant quadrotor control"
links:
  doi: "10.1109/IROS60139.2025.11247554"
  arxiv: "2503.09622"
  code: "https://github.com/varadVaidya/adapt-drones"
  video: "https://www.youtube.com/watch?v=uZMfvKfr6Lg"
citation:
  title: "Dynamics-Invariant Quadrotor Control using Scale-Aware Deep Reinforcement Learning"
  authors:
    - "Varad Vaidya"
    - "Jishnu Keshavan"
  date: "2025/10/19"
  venue: "2025 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)"
  arxiv: "2503.09622"
  doi: "10.1109/IROS60139.2025.11247554"
bibtex: |
  @inproceedings{11247554,
    author    = {Vaidya, Varad and Keshavan, Jishnu},
    booktitle = {2025 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)},
    title     = {Dynamics-Invariant Quadrotor Control using Scale-Aware Deep Reinforcement Learning},
    year      = {2025},
    month     = {oct},
    pages     = {2368-2375},
    doi       = {10.1109/IROS60139.2025.11247554},
    eprint    = {2503.09622},
    archivePrefix = {arXiv}
  }
tags: ["quadrotors", "reinforcement-learning", "adaptive-control", "sim-to-real"]
---

## Overview

Most learned quadrotor controllers are tuned to a single vehicle's mass, inertia, and thrust-to-weight characteristics. When the airframe changes—or when payloads and wind disturbances shift flight dynamics—policies degrade rapidly or require expensive retraining.

In this work (presented at **IROS 2025** in Hangzhou, China), we formulate a **dynamics-invariant** normalized representation combined with scale-aware randomization and rapid latent adaptation. A single deep reinforcement learning policy generalizes zero-shot across vehicles spanning **30 g to 2.1 kg** without per-platform retuning.

## Key Results

- **Cross-scale generalization**: Controls quadrotors from micro Crazyflie-class platforms (30 g) up to 2.1 kg rigs with a single set of weights.
- **Stronger adaptation**: Outperforms baseline adaptive DRL controllers by **+85%** in tracking performance under large dynamics variations.
- **Real-world validation**: Deployed across **200+ real Crazyflie 2.1 flights** under payload shifts and wind disturbances, achieving **< 0.05 m RMSE**.

![System architecture block diagram](architecture.png)
*Overview of the scale-aware dynamics-invariant policy and latent adaptation pipeline.*

![Long-exposure trajectory tracking flight](hero.png)
*Real-world trajectory tracking flights validating adaptive flight performance.*

![Wind disturbance evaluation](wind_results.png)
*Tracking robustness under external wind disturbances.*
