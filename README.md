**Description:**
This project is a recreation of the classic arcade game Pong. Unlike the standard two-player version, this version is a single-player mode against an autonomous AI opponent. The game features difficulty scaling (the ball accelerates with every hit), collision physics, and a custom-built user interface. This project is a good example of game loop architecture and vector-based movement.

**Purpose of project:**
As the Founder and President of my school’s Programming Club, I often mentor younger students who want to jump straight into complex game engines like Unity without understanding the basics. I built this project to serve as a "Gold Standard" demonstration for the club. I wanted to prove that mastering the fundamentals like classes, inheritance, and vector math is more important than using fancy tools. It started as a teaching resource, but it evolved into a personal challenge to engineer the "perfect" loop where the AI feels human rather than robotic.

**Tech Stack:**
Language: Python
Library: Turtle Graphics (Standard Library)
Concepts: Object-Oriented Programming (OOP), Vector Physics, State Management

**Difficulties:**
A common issue in simple physics engines is the ball getting stuck inside the paddle, causing it to vibrate rapidly. I overcame this by implementing velocity-dependent collision checks. The code now validates that the ball is actually moving towards the paddle before triggering a bounce, making the gameplay smoother.
Initially, the AI was impossible to beat because it moved instantly to the ball's Y-coordinate. I had to engineer "human" flaws into the logic. I added a speed cap (AI_SPEED) slightly lower than the player's speed and implemented a "reaction deadzone" so the AI doesn't jitter when the ball is moving straight.

**Changes for the future:**
I plan to replace the hardcoded AI logic with a NEAT (NeuroEvolution of Augmenting Topologies) neural network, allowing the AI to actually "learn" how to play over time.
