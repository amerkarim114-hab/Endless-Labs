# Endless Labs

35 self-contained HTML5 canvas simulations by Amer Karim. Each runs forever (requestAnimationFrame loop, auto-restart when a scene ends), saves its state in localStorage, pauses when the tab is hidden, and supports `?warm=N` to pre-run N frames.

Engines: heart rain, Lorenz attractor, Game of Life, double pendulum, flow field, wave interference, N-body orbits. Each has 5 parameter sets.

`code/lorenz.py` is a Python RK4 solver for the same Lorenz system (`python3 code/lorenz.py`).

Built with JavaScript, HTML5 Canvas, Python. Author: Amer Karim.
