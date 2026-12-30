## Curvature of a plane and a cylinder

Roll a sheet of paper into a cylinder without stretching it. A line parallel to the axis stays straight. A line perpendicular to the axis becomes a circular arc. The lengths and angles on the sheet stay the same.

Gauss proved that these measurements determine Gaussian curvature. The plane and the cylinder therefore have the same Gaussian curvature. The ring torus illustrates this result on a surface where the curvature changes sign.

## From curves to surfaces

For a curve parametrized by arc length $s$, the unit tangent $T$ gives the direction of motion. Curvature measures how fast that direction changes.

$$\kappa(s)=\left\|\frac{dT}{ds}\right\|$$

At a point with positive curvature, the circle that best approximates the curve has radius $1/\kappa$. The radius decreases as the curvature increases.

[plate3]

A surface has many possible directions of travel at each point. A parametrization $x(u,v)$ takes a region of the plane and maps it onto a patch of the surface.

[plate4]

If the two coordinate tangent vectors $x_u$ and $x_v$ are linearly independent, they span the tangent plane. A path on the surface has velocity $u'x_u+v'x_v$.

[plate6]

## The surface metric

The **first fundamental form** determines the squared length of a tangent vector. Write $E=\langle x_u,x_u\rangle$, $F=\langle x_u,x_v\rangle$ and $G=\langle x_v,x_v\rangle$. The squared length of a small displacement is

$$ds^2=E\,du^2+2F\,du\,dv+G\,dv^2.$$

These three functions make up the metric in our coordinates. On the cylinder, choose distance around the circumference and height as coordinates. Locally the metric is $du^2+dv^2$, the same metric as on the flat sheet.

## The Gauss map

At each point on the torus, draw an outward unit normal. Move each vector to the origin without changing its direction. The tips now lie on the unit sphere. This assignment of a unit normal $N$ to each point is the Gauss map.

[plate9]

Look at the circle along the top of the torus. Each normal points vertically upward. The Gauss map sends that entire circle to a single point, the north pole.

[plate10]

The differential $dN$ measures how that normal changes as we move. Differentiating $\langle N,x_u\rangle=\langle N,x_v\rangle=0$ and using $x_{uv}=x_{vu}$ gives the symmetry that makes $dN$ self-adjoint.

## Two directions of bending

The **second fundamental form** measures bending in a chosen direction. Its coefficients $e,f,g$ are the normal components of $x_{uu},x_{uv},x_{vv}$. The extreme values of normal curvature are the principal curvatures, $k_1$ and $k_2$. Their product is Gaussian curvature.

$$K=k_1k_2=\det(-dN).$$

A cylinder bends around its circumference but has zero curvature along its axis. One factor vanishes, so the product is zero. That explains why its Gaussian curvature agrees with the plane’s.

[plate8]

## Two calculations of Gaussian curvature

Take a circle of radius one and revolve it around an axis two units from its center. Let $\theta$ measure rotation around that axis and $\varphi$ measure the angle around the tube. Write $\rho=2+\cos\varphi$.

$$x=(\rho\cos\theta,\rho\sin\theta,\sin\varphi).$$

**First calculation.** Differentiate the outward normal along the two coordinate directions. With the sign convention in the paper, the principal curvatures are $-1$ and $-\cos\varphi/\rho$. Their product gives

$$K=\frac{\cos\varphi}{2+\cos\varphi}.$$

Move the slider from the outer equator to the inner equator. At the top, one principal curvature is zero. On the inner side, the principal curvatures have opposite signs.

[interactive]

[plate11]

**Second calculation.** Use only the metric $ds^2=\rho^2\,d\theta^2+d\varphi^2$. The Gauss equation derived below reduces in these coordinates to $K=-\rho''/\rho$. Since $\rho''=-\cos\varphi$, we recover the same answer.

$$K(0)=\tfrac13,\quad K(\pi/2)=0,\quad K(\pi)=-1.$$

## Why the calculations agree

The Weingarten equations express $N_u$ and $N_v$ in the tangent basis. Taking the determinant gives a formula that still uses both fundamental forms.

$$K=\frac{eg-f^2}{EG-F^2}.$$

To eliminate the normal terms, follow the moving frame $x_u,x_v,N$. Each second derivative of $x$ splits into two tangent components and one normal component. For example,

$$x_{uu}=\Gamma^1_{11}x_u+\Gamma^2_{11}x_v+eN.$$

[plate13]

The tangent coefficients, called Christoffel symbols, follow from differentiating the metric coefficients. Differentiating $x_{uu}$ in the $v$ direction must give the same vector as differentiating $x_{uv}$ in the $u$ direction.

Compare the coefficients of $x_v$. If $a_{21}$ and $a_{22}$ denote the $x_v$ components of $N_u$ and $N_v$, the terms involving the normal combine to give

$$ea_{22}-fa_{21}=-E\frac{eg-f^2}{EG-F^2}=-EK.$$

Every remaining term uses only Christoffel symbols and their first derivatives. Since $E>0$, we can solve for $K$ using just the metric and its derivatives through order two. The full coefficient calculation appears in equation (10.2) on page 13.

**Gauss’s Theorema Egregium.** A local isometry preserves Gaussian curvature. If two points have different Gaussian curvatures, no distance-preserving map between their neighborhoods can take one point to the other.

## Reflection and acknowledgments

In my earlier research with two other students, we combined the hyperbolic half-plane with taxicab geometry. The norms in that space did not come from inner products, so we could not apply Gauss’s theorem. I wanted to understand why.

For more than three months, Dr. Dylan Helliwell and I met several times a week to work through Manfredo do Carmo’s *Differential Geometry of Curves and Surfaces*. We worked through the book ourselves without AI, solved exercises by hand, and developed our own parametrization of the torus.

Both calculations gave the same result for our torus. I thank Dr. Helliwell for his guidance on both projects.

## References

1. M. P. do Carmo, *Differential Geometry of Curves and Surfaces*. Prentice-Hall, 1976.
2. V. J. Katz, *A History of Mathematics: An Introduction*. Addison-Wesley, third edition, 2009.
