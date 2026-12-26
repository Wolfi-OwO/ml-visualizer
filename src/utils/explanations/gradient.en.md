Gradient descent finds the minimum of a function without ever solving for it. Instead of
computing the answer, the method feels its way there: from a starting point $x_0$ it looks
at the slope $f'(x)$ and takes a step the opposite way, downhill. Then again, and again.

$$x_{\text{new}} = x - \eta \cdot f'(x)$$

How large such a step is depends on the learning rate $\eta$. For our parabola $f'(x) = x$,
so the iteration is simply $x_{\text{new}} = (1 - \eta)\,x$: every step shrinks $x$ by the
same factor. With a small learning rate the point crawls towards the minimum and 20
iterations do not get far; the closer $\eta$ is to 1, the more directly it arrives. The
slider goes up to 0.95, so the method always converges here. Overshooting would only start
at $\eta > 1$, and divergence, flying further away with every step, only at $\eta > 2$.

In the chart the grey curve is the function itself, the teal points are the steps already
taken and the orange point is where it is now. The dashed line is the tangent, the slope
the next step follows. The minimum is at $x = 0$.
