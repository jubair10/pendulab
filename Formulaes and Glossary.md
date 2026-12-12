# Formulaes and Glossary


pivot $(x_0, y_0)$

Length $(L)$
$\theta$ -- angles with respect to downward y-axis


### Position
$(x, y) = (Lsin(\theta), -Lcos(\theta))$

$\boxed{\vec{r} = \begin{bmatrix} \sin(\theta)  \\-\cos(\theta) \end{bmatrix}}$

### Angular Velocity
$\boxed {\omega=\frac{d\theta}{dt}}$

### Alpha -- Angular acceleration
$\boxed{
\alpha=\frac{d\omega}{dt}
=\frac{d^2\theta}{dt^2}
}$

### Velocity

$\boxed{\vec{v} = \frac{d\vec r}{dt} = L\omega\begin{bmatrix} \cos(\theta)  \\\sin(\theta) \end{bmatrix}}$

$v=L|\omega|$

### Acceleration
$
\boxed{\vec{a} = L\begin{bmatrix}
\alpha\cos(\theta)-\omega^2\sin(\theta)\
\alpha\sin(\theta)+\omega^2cos(\theta)
\end{bmatrix}}
$

### Equation of Motion

$\boxed{\alpha=-\frac{g}{L}\sin(\theta)}$

### Kinetic Energy

$\boxed{E_k=\frac{1}{2}mL^2\omega^2}$
### Potential Energy
$\boxed{E_p=-mgL(1-\cos(\theta))}$
### Total Energy
$\boxed{E_{total}=E_k + E_p =\frac{1}{2}mL^2\omega^2-mgL(1-\cos(\theta))}$


### Numerical Integraion (Velocity Verlet)
#### Angluar Position
$
\boxed{\theta_{n+1}=\theta_n+\omega_n\Delta t+\frac{1}{2}\alpha_n\Delta t^2}
$
#### Angluar Acceleration
$
\boxed{\alpha_{n+1}=-\frac{g}{L}\sin(\theta_{n+1})}
$

#### Angluar Velocity
$
\boxed{\omega_{n+1}=-\omega_n + \frac{\alpha_n+\alpha_{n+1}}{2}\Delta t}
$
