+++
title = "Tempered Bouncy Particle Sampler for Heavy-tailed Targets"
description = "Slides: Tempered Bouncy Particle Sampler for heavy-tailed targets (joint work with Aleksandar Mijatović)."
type = "slides"

# Shown next to this deck on the Presentations page.
videos = [
  { label = "video, Part I", url = "https://www.youtube.com/watch?v=HhlTlsyhhzY" },
  { label = "video, Part II", url = "https://www.youtube.com/watch?v=tX93nqGz1WU" },
]
+++
<!--
  Translated from "slides content (LaTeX)/TBPS/main.tex".
  Each <section> is one Beamer frame. class="fragment" = \pause / overlay step.
  Maths uses the Beamer macros (\cL, \Ltr, \ud, \ip, ...) defined in layouts/slides/single.html.
  In maths, write "<" as \lt (a bare "<" can be mistaken for an HTML tag).
-->

<!-- ===================== Title ===================== -->
<section class="title-slide" id="title">
  <h1>Tempered Bouncy Particle Sampler for Heavy-tailed Targets</h1>
  <p><strong>Vinayak Niraj</strong></p>
  <p>Department of Statistics, University of Warwick</p>
  <p style="margin-top:1.2em">(Joint work with Aleksandar Mijatović)</p>
</section>

<section id="outline">
  <h2>Outline</h2>
  <ol>
    <li><a href="#/bps">Setting and main results</a></li>
    <li><a href="#/hypocoercivity">Intro to Hypocoercivity</a></li>
    <li><a href="#/heavy-tails">Towards heavy tails</a></li>
  </ol>
</section>

<!-- ===================== 1. Setting and main results ===================== -->
<section id="bps" class="dense">
  <p class="section-label">Setting and main results</p>
  <h2>Bouncy Particle Sampler (BPS)</h2>
  <p>Aim: Sample from target $\color{blue}\mu(\ud x) \propto e^{-{U}(x)}\ud x$ on $\R^d$.</p>
  <div class="fragment">
    <p>BPS targeting potential ${\color{blue}U(x)}$:</p>
    $$\begin{aligned}
        X_t = X_0 &+ \int_0^t V_s \, \ud s\\
        V_t =V_0  &+  \int_0^t (R_{\nabla U  (X_s)} V_{s-} - V_{s-}) \, \ud N_s^\mathrm{b} + \int_0^t(\tilde V_s - V_{s-}) \,\ud N_s^\mathrm{r}
    \end{aligned} \tag{BPS}$$
    <p>$(N_t^\rb)_{t \geq 0}$ and $(N_t^\rr)_{t \geq 0}$ are counting processes corresponding to the ringing of <em>bounce</em> clock and <em>refresh clock</em> respectively.</p>
  </div>
</section>

<section>
  <p class="section-label">Setting and main results</p>
  <h2>Bouncy Particle Sampler (BPS)</h2>
  <div class="cols" style="align-items:center">
    <div style="flex:0 0 44%"><img src="BPS.png" alt="BPS trajectory: straight-line motion, a bounce off a level set of U at time τ_b, and a velocity refresh at time τ_r" style="width:100%;margin:0"></div>
    <div>
      <ul>
        <li>Between events: $\ud X_t = V_t\, \ud t $ and $\ud V_t = 0$.</li>
        <li><em>Bounce</em> rate: $\lambda_{\rb}(x,v)=\ip{v}{{\color{blue}\nabla U(x)}}_+$,<br>
            Bounce map: $R_{\color{blue} \nabla U (x)} v \coloneqq v - 2|{\color{blue}\nabla U (x)}|^{-2}\langle v , {\color{blue} \nabla U (x)\rangle \nabla U (x) }$.</li>
        <li><em>Refresh</em> rate: $\lambda_\rr > 0$ constant. $\tilde V_s \sim \cN(0, I_d)$</li>
      </ul>
    </div>
  </div>
</section>

<section>
  <p class="section-label">Setting and main results</p>
  <h2>Problem: heavy tails defeats BPS</h2>
  <p>Main example <strong>(ME)</strong>:</p>
  $$\begin{aligned}
    \text{Density:} \quad {\color{blue}e^{-U(x)}} &\propto \frac{1}{(1 + |x|)^{d + r}}, \quad \text{ for $r>0$};\\
    \text{Potential:} \quad {\color{blue}U(x)}&\asymp (d+r)\log |x|, \quad  \text{ as $|x|\to\infty$}.
  \end{aligned}$$
  <ul class="fragment">
    <li>Bounce rate $\lambda_{\rb}(x,v)=\ip{v}{{\color{blue}\nabla U(x)}}_+$.</li>
    <li>In <strong>(ME)</strong>, $|{\color{blue}\nabla U(x)}|\to0$ as $|x|\to\infty$ making bounce clock inactive in tails.</li>
    <li>Refresh $\tilde V_s\sim \cN(0,I_d) = O(1)$. Therefore, $V_t$ is bounded with high probability, implying
        $\lambda_{\rb}(x,V_t)\to0$ as $|x|\to\infty$. (Random-Walk behaviour in tails.)</li>
    <li>Hence $\|\mathrm{Law}(X_t)-\mu\|_{\textrm{TV}} \rightarrow 0$ <strong>only polynomially</strong> as $t\to\infty$
        <span class="cite">[<a href="#/references">RR23</a>; <a href="#/references">ADW21</a>]</span>.</li>
  </ul>
  <p class="fragment"><strong>Goal</strong>: <span class="purple">increase the tail velocity scale to obtain exponential convergence, while retaining piece-wise linear trajectories.</span></p>
</section>

<section class="dense">
  <p class="section-label">Setting and main results</p>
  <h2>Tempered Bouncy Particle Sampler</h2>
  <p>Choose smooth $\color{red} \sigma:\R^d\to[1,\infty)$ and define the Hamiltonian</p>
  $$H(x,v)={\color{blue}U(x)}+\frac{|v|^2}{2{\color{red}\sigma^2(x)}} +d\log{\color{red}\sigma(x)}.$$
  $$\begin{aligned}
        X_t = X_0 &+ \int_0^t V_s \, \ud s,\\
        V_t =V_0  &+  \int_0^t (R_{\nabla_x H  (X_s, V_{s-})} V_{s-} - V_{s-}) \, \ud N_s^\mathrm{b} + \int_0^t(\tilde V_s - V_{s-}) \,\ud N_s^\mathrm{r},
  \end{aligned} \tag{T-BPS}$$
  <ul>
    <li>As in BPS, between events: $\ud X_t=V_t \, \ud t$, $\ud V_t=0$.</li>
    <li>Bounce rate: $\lambda_{\rb}(x,v)=\ip{v}{\nabla_xH(x,v)}_+$ with jump $v\mapsto R_{\nabla_xH(x,v)}v$.</li>
    <li>Refresh rate $\lambda_{\rr}$: $\tilde V\sim\kappa_x=\cN(0,{\color{red}\sigma^2(x)}I_d)$ (position-dependent refresh distribution).</li>
  </ul>
</section>

<section>
  <p class="section-label">Setting and main results</p>
  <h2>Invariant law of T-BPS and the role of tempering</h2>
  <p>With $H(x,v)={\color{blue}U(x)}+\frac{|v|^2}{2{\color{red}\sigma^2(x)}} +d\log{\color{red}\sigma(x)}$, invariant law of T-BPS is</p>
  $$\mu_\sigma(\ud x,\ud v) ={\color{blue}\mu(\ud x)}\,\kappa_x(\ud v) \propto e^{-H(x,v)}\ud x\,\ud v.$$
  <ul>
    <li>The position marginal remains exactly $\color{blue}\mu$.</li>
    <li class="fragment">Refresh at $X_t = x$ follows $\tilde V_t\sim\kappa_{x}=\cN(0,{\color{red}\sigma^2(x)}I_d)$. Thus typical magnitude
      $$|V_t|\asymp\,{\color{red}\sigma(x)} \quad \text{and} \quad \lambda_\rb(x, V_t) \asymp {\color{red}\sigma(x)} |\nabla U(x)|.$$
      Guess: $\color{red}\sigma$ should be chosen to keep $\lambda_\rb(x, V_t) \asymp 1$.</li>
  </ul>
</section>

<section class="dense">
  <p class="section-label">Setting and main results</p>
  <h2>Results: I</h2>
  <p>Set $\langle x \rangle \coloneqq \sqrt{1 + |x|^2}$ for $x \in \R^d$. Define the semigroup $\cP_t f(x, v) \coloneqq \E_{(x, v)}[f(X_t, V_t)]$</p>
  <div class="fragment" data-fragment-index="1">
    <div class="box"><strong>Theorem</strong> <span class="cite">[<a href="#/references">MN26</a>]</span> For the below cases, we have that
      $$\|\cP_t f \|_{L^2(\mu_\sigma)}^2 \leq 3 e^{- \nu t} \|f\|^2_{L^2(\mu_\sigma)}  \quad \text{for $f$ with $\mu_\sigma(f) = 0$.}$$
    </div>
    <table>
      <thead><tr>
        <th>Target potential $\color{blue}U(x)$</th><th>$\color{red}\sigma(x)$</th><th>$\nu^{-1}$</th>
        <th class="fragment" data-fragment-index="2">Mixing time in $\chi^2$</th>
      </tr></thead>
      <tbody>
        <tr><td>Polynomial $(d+r)\log\langle x\rangle$, $r > 0$</td><td>$\langle x\rangle$</td><td>$O(d^5)$</td>
            <td class="fragment" data-fragment-index="2">$O(d^6)$</td></tr>
        <tr><td>Sub-exponential $\langle x\rangle^p$, $0\lt p\lt 1$</td><td>$\langle x\rangle^{1-p}$</td><td>$O(d^5)$</td>
            <td class="fragment" data-fragment-index="2">$O(d^6)$</td></tr>
        <tr><td>Exponential or thinner</td><td>$1$</td><td>$O(1)$</td>
            <td class="fragment" data-fragment-index="2">$O(d)$</td></tr>
      </tbody>
    </table>
  </div>
  <div class="r-stack">
    <p class="fragment fade-in-then-out" data-fragment-index="2">Previously $O(\exp(d))$ mixing time has been found in <span class="cite">[<a href="#/references">And+26</a>]</span> for Random Walk Metropolis on heavy tails.</p>
    <p class="fragment" data-fragment-index="3">Note: the same $\color{red}\sigma$ remains valid under bounded perturbations of $\color{blue}U$.
      Hence multimodality and anisotropy are allowed away from the tails.</p>
  </div>
</section>

<!-- ===================== 2. Intro to Hypocoercivity ===================== -->
<section id="hypocoercivity">
  <p class="section-label">Intro to Hypocoercivity</p>
  <p>Consider the overdamped Langevin dynamics (OLD) with invariant distribution $\color{blue}\mu(\ud x)\propto e^{-{U}(x)}\ud x$ on $\R^d$ given by the SDE:</p>
  $$\ud Y_t = - \nabla U (Y_t)\, \ud t + \sqrt{2} \,\ud W_t, \quad t \geq 0.$$
  <p class="fragment fade-in-then-out purple" data-fragment-index="1">Note: This is a reversible process.</p>
  <ul>
    <li class="fragment" data-fragment-index="2">Define the corresponding semigroup $(\cS_t)_{t \geq 0}$ by $\cS_t f(y) \coloneqq \E_y[f(Y_t)]$.</li>
    <li class="fragment purple" data-fragment-index="3">Aim: study rate of convergence $\cS_t f  \rightarrow  \mu(f)$ (i.e. the speed of $\cS_t f \rightarrow 0$ for $f \in L^2(\mu)$ with $\mu(f)=0$).</li>
    <li class="fragment" data-fragment-index="4">Therefore, we look at $\frac{\ud}{\ud t } \|\cS_t f \|_{L^2(\mu)}^2$ for $f$ with $\mu(f) = 0$.</li>
  </ul>
</section>

<section class="dense">
  <p class="section-label">Intro to Hypocoercivity</p>
  <ul>
    <li>Using chain rule, we get
      $$-\frac{\ud }{\ud t} \|\cS_t f \|_{L^2(\mu)}^2=-\frac{\ud}{\ud t }\langle \cS_t f, \cS_t f \rangle_{L^2(\mu)} = 2\langle \cS_t f, -\cL_0 \cS_t f \rangle_{L^2(\mu)}, $$
      where $\cL_0 = -\nabla^\star \nabla$ is the generator of the semigroup $(\cS_t)_{t \geq 0}$ of the Overdamped Langevin dynamics (OLD) $\ud Y_t = - \nabla U (Y_t)\, \ud t + \sqrt{2} \,\ud W_t$.</li>
    <li class="fragment" data-fragment-index="1"><strong>Def.:</strong> $\cL_0$ is <strong>coercive</strong> if there exists $m > 0$ such that
      $$\langle g, -\cL_0 g \rangle_{L^2(\mu)} \geq m\| g \|_{L^2(\mu)}^2 \text{ for all $g \in \mathrm{Dom}(\cL_0)$ with $\mu(g) = 0$}.$$</li>
  </ul>
  <div class="r-stack" style="margin-left:1.1em">
    <div class="fragment fade-in-then-out" data-fragment-index="2">Consequence of coercivity:
      $$\frac{\ud }{\ud t} \|\cS_t f \|_{L^2(\mu)}^2 \leq -2 m  \|\cS_t f \|_{L^2(\mu)}^2 \xRightarrow[\text{Gr\"onwall}]{} \|\cS_t f \|_{L^2(\mu)}^2 \leq e^{-2mt} \|f\|^2_{L^2(\mu)}. $$
    </div>
    <div class="fragment" data-fragment-index="3">Coercivity of $\cL_0 = - \nabla^\star \nabla$ $\Leftrightarrow$ Poincaré-inequality for $\mu$.
      $$\| \nabla f \|_{L^2(\mu)}^2 \geq m \| f\|^2_{L^2(\mu)} \quad \text{for all $f$ differentiable with $\mu(f) = 0$} .$$
    </div>
  </div>
</section>

<section>
  <p class="section-label">Intro to Hypocoercivity</p>
  <p>Next, consider the underdamped Langevin dynamics (ULD) with invariant distribution $\tilde \mu = \mu \otimes \kappa$ (where $\kappa$ is the Gaussian on $\R^d$), given by the following SDE on $\R^d \times \R^d$.</p>
  $$\ud X_t = V_t \, \ud t,\qquad \ud V_t = - \nabla U (X_t)\, \ud t  - \lambda V_t\, \ud t  +  \sqrt{2\lambda} \, \ud W_t.$$
  <div class="fragment">
    <p>The semigroup of the above has the generator</p>
    $$\tilde \cL = \underbrace{v \cdot \nabla_x - \nabla U \cdot \nabla_v}_{\Ltr \text{ (transport part)}} + \lambda \underbrace{(-\nabla_v^\star \nabla_v)}_{\Lv \text{ (OU part)}}.$$
  </div>
</section>

<section>
  <p class="section-label">Intro to Hypocoercivity</p>
  $$\tilde \cL = \underbrace{v \cdot \nabla_x - \nabla U \cdot \nabla_v}_{\Ltr \text{ (transport part)}} + \lambda \underbrace{(-\nabla_v^\star \nabla_v)}_{\Lv \text{ (OU part)}}$$
  <p>This is <strong>non-coercive</strong>:</p>
  $$\langle g, - \tilde \cL g \rangle_{L^2(\tilde \mu)} = \underbrace{\langle g, -  \Ltr g \rangle_{L^2(\tilde \mu)}}_{ = 0 \text{ as } \Ltr^\star = - \Ltr.} + \lambda \langle g, -  \Lv g \rangle_{L^2(\tilde \mu)}= \lambda \|\nabla_v g \|^2_{L^2(\tilde \mu)}.$$
  <p>and $\|\nabla_v g \|_{L^2(\tilde \mu)}^2 \ngeq m \|g \|_{L^2(\tilde \mu)}^2 $ for any $m > 0$ and $g$ independent of $v$ variable.</p>
  <div class="fragment purple">
    <p>Intuition: "Randomness" only seeps into the $v$ variable at any instant, whereas the norm $\|\cdot \|_{L^2(\tilde \mu)}$ measures fluctuations in both $x$ and $v$ variables.</p>
    <p>It takes time for randomness to enter $x$.</p>
  </div>
</section>

<section>
  <p class="section-label">Intro to Hypocoercivity</p>
  <h2>A much simpler kinetic example: pendulum with friction</h2>
  <div class="cols">
    <div style="flex:0 0 28%">
      $$\frac{\ud}{\ud t } x_t = v_t,\qquad \frac{\ud}{\ud t } v_t = - x_t - v_t.$$
      <img src="pendulum_arcs.png" alt="Pendulum with displacement x_t along the arc and velocity v_t" style="width:100%;margin:0">
    </div>
    <div>
      <ul>
        <li class="fragment">Want to study exponential decay to $(x, v) = (0, 0)$.</li>
        <li class="fragment">Guess: study decay of energy/norm
          $$\frac{1}{2}\frac{\ud }{\ud t }(x_t^2 + v_t^2) = - v_t^2 \nleq -m(x_t^2 + v_t^2),$$
          for any $m > 0$. Doesn't work.</li>
        <li class="fragment">Ans: Choose $V(x, v) = x^2 + v^2 +  xv$. Then
          $$\frac{\ud }{\ud t } V(x_t , v_t) \leq - V(x_t, v_t) \Rightarrow V(x_t, v_t) \leq e^{-t} V(x_0, v_0). $$</li>
        <li class="fragment purple">Twisting the norm makes it coercive! And $$\frac{1}{2}(x^2 + v^2)\leq V(x, v) \leq \frac{3}{2} (x^2 + v^2).$$</li>
      </ul>
    </div>
  </div>
</section>

<section>
  <p class="section-label">Intro to Hypocoercivity</p>
  <h2>Operator analogue: Twisted $H^1$ norms</h2>
  <p>For the underdamped Langevin dynamics semigroup $( \cP_t)_{t \geq 0}$, <span class="cite">[<a href="#/references">Vil06</a>]</span> defines twisted $H^1$ norm</p>
  $$\cV (f) \coloneqq \| f \|_{L^2(\tilde \mu)}^2 + a \|\nabla_x f \|^2_{L^2(\tilde \mu)} +b \langle \nabla_x f, \nabla_v f \rangle_{L^2(\tilde \mu)} + c \|\nabla_v f\|^2_{L^2(\tilde \mu)}.$$
  <div class="fragment">
    <p>Then we have coercivity. I.e., there exists a constant $ m_{H^1} > 0$ such that</p>
    $$\frac{\ud  }{\ud t } \cV( \cP_t f) \leq - m_{H^1} \cV ( \cP_t f).$$
  </div>
</section>

<section>
  <p class="section-label">Intro to Hypocoercivity</p>
  <h2>Another approach: Time averaging</h2>
  <p>Evolve the process along a time interval $[0, \tau]$, and accumulate coercivity. <span class="cite">[<a href="#/references">Alb+24</a>]</span></p>
  <p><strong>Flow Poincaré inequality</strong> <span class="cite">[<a href="#/references">EL26</a>]</span> There exists $m_\tau > 0$ such that</p>
  $$\int_0^\tau \langle \cP_t f, -\tilde \cL \cP_t f \rangle_{L^2(\tilde \mu)} \,\ud t  \geq m_\tau \int_0^\tau \|\cP_t f\|^2_{L^2(\tilde \mu)}\, \ud t, $$
  <p>even though $\nexists\, m > 0$ such that $\langle \cP_t f ,- \tilde \cL \cP_t f \rangle_{L^2(\tilde \mu)} \geq m \|\cP_t f \|^2_{L^2(\tilde \mu)}$.</p>
  <p>This gives exponential decay rates for the ULD semigroup.</p>
</section>

<section class="dense">
  <p class="section-label">Intro to Hypocoercivity</p>
  <h2>Yet another approach: DMS Hypocoercivity</h2>
  <p>Use the following Lyapunov functional <span class="cite">[<a href="#/references">DMS10</a>; <a href="#/references">FLL26</a>]</span>:</p>
  $$\cV_\delta (f) \coloneqq \frac{1}{2}\|f\|_{L^2(\tilde \mu)}^2 - \delta\langle f, \underbrace{(m - \cL_0)^{-1} \Pi \Ltr^\star}_{\cA} f \rangle_{L^2(\tilde \mu)} \quad \text{for $\delta > 0$ sufficiently small}$$
  <p>and the velocity-averaging operator $\Pi f (x) = \int_{\R^d}f(x, w) \kappa (\ud w )$.</p>
  <p>With $\cE_\delta(\cP_t f ):=-\frac{\ud }{\ud t } \cV_\delta(\cP_t f)$, we get $$\cE_\delta(f) \geq  m_\delta\cV_\delta(f),\quad \text{for $f$ with $\tilde\mu(f) = 0$.}$$</p>
  <div class="fragment">
    <p><strong>Ingredients:</strong></p>
    <ul>
      <li>The ULD ($\tilde \cL$) has to be the <strong>second-order lift</strong> <span class="cite">[<a href="#/references">Ebe+25</a>, Def. 1]</span> of the OLD ($\cL_0$):
        $$ \Pi\Ltr^\star \Ltr g  = -\cL_0 g  ,\quad \Pi \Ltr g  = 0 \text{ for $g \in \mathrm{Dom}(\cL_0)$.}$$</li>
      <li>$\cL_0$ has to be coercive. (A Poincaré inequality needs to hold for $\mu$.)</li>
    </ul>
  </div>
</section>

<section class="dense">
  <p class="section-label">Intro to Hypocoercivity</p>
  <h2>Second-order lift: scaling limits?</h2>
  $$\tilde\cL = \Ltr +  \lambda \Lv$$
  <p>where $\Ltr$ is a <em>transport</em> part, and $\Lv$ is a <em>collision</em> part (only in velocity). $\Pi$ velocity averaging operator.</p>
  <div class="cols">
    <div>
      <p><strong>Averaging:</strong></p>
      $$\tilde \cL^\epsilon = \Ltr + \frac{1}{\epsilon} \cL_v,$$
      $$\lim_{\epsilon \rightarrow 0} \cL^\epsilon g(x) = \Pi\, \Ltr g(x).$$
    </div>
    <div>
      <p><strong>Homogenization:</strong></p>
      $$\tilde \cL^\epsilon = \frac{1}{\epsilon}\left(\Ltr + \frac{1}{\epsilon} \cL_v\right)$$
      $$\lim_{\epsilon \rightarrow 0} \cL^\epsilon g(x) = -\Pi\, \Ltr\Lv^{-1}\Ltr g(x)$$
      <p>And if $\Lv \Ltr \Pi = \Ltr^\star \Pi$ holds then,</p>
      $$\lim_{\epsilon \rightarrow 0} \cL^\epsilon g(x) = -\Pi\, \Ltr^\star\Ltr g(x)$$
    </div>
  </div>
</section>

<!-- ===================== 3. Towards heavy tails ===================== -->
<section id="heavy-tails">
  <p class="section-label">Towards heavy tails</p>
  <h2>No Poincaré inequality for heavy tailed $\color{blue}\mu$</h2>
  <p>Overdamped Langevin $\cL_0 = -\nabla^\star \nabla $ is no more coercive:</p>
  <p>$\nexists \, m > 0$ such that</p>
  $$\begin{aligned}m\|g\|_{L^2(\mu)}^2 &\leq \int_{\R^d}|\nabla g(x)|^2\,\ud\mu(x) \quad \text{for all } g \text{ with } \mu(g) = 0\\
    \Leftrightarrow \|g\|_{L^2(\mu)}^2 &\leq \int_{\R^d} \frac{1}{m} |\nabla g (x)|^2\, \ud \mu (x).
  \end{aligned}$$
  <div class="fragment">
    <p><strong>To accommodate heavy tails:</strong> replace constant $\frac{1}{m}$ with weight $\sigma^2(\cdot)$.</p>
    <p><strong>Weighted Poincaré inequality:</strong></p>
    $$\|g \|^2_{L^2(\mu)} \leq \int_{\R^d} \sigma^2 |\nabla g |^2\, \ud \mu \quad \text{for all } g \text{ with } \mu(g) = 0$$
  </div>
</section>

<section>
  <p class="section-label">Towards heavy tails</p>
  <p><strong>Weighted Poincaré inequality:</strong></p>
  $$\begin{aligned}
    \|g \|^2_{L^2(\mu)} &\leq \int_{\R^d} \sigma^2 |\nabla g |^2\, \ud \mu \quad \text{for all } g \text{ with } \mu(g) = 0\\
    &= \langle g,  \nabla^\star \sigma^2 \nabla g \rangle_{L^2(\mu)}
  \end{aligned}$$
  <p>gives coercivity of generator $\cL_\sigma = - \nabla^\star \sigma^2 \nabla $ of the $\R^d$-valued SDE</p>
  $$\ud Y_t =   \left( 2 \sigma(Y_t) \nabla \sigma(Y_t) - \sigma^2(Y_t) \nabla U (Y_t)\right) \ud t + \sqrt 2  \sigma(Y_t) \,\ud W_t.$$
  <p>This is the Tempered Langevin dynamics (TLD), which is reversible with stationary distribution $\color{blue} \mu(\ud x) \propto  e^{-U(x)} \ud x $.</p>
  <p class="fragment">We show that the T-BPS generator $\cL$ is a <strong>second-order lift</strong> of the TLD generator $\cL_\sigma$.</p>
</section>

<section class="dense">
  <p class="section-label">Towards heavy tails</p>
  <h2>Hypocoercivity for T-BPS semigroup $(\cP_t)_{t \in \R_+}$</h2>
  <p>With T-BPS transport part</p>
  $$ \Ltr f  (x, v) = \langle v, \nabla_x f(x, v)  \rangle + \langle v,\nabla_x H(x, v)  \rangle_+ (f(x, R_{\nabla_x H(x, v)} v ) - f(x, v)),$$
  <p>we propose the Lyapunov functional</p>
  $$\cV_\delta (f) \coloneqq \frac{1}{2}\|f\|_{L^2(\mu_\sigma)}^2 - \delta\langle f, (m - \cL_\sigma)^{-1} \Pi \Ltr^\star f \rangle_{L^2(\mu_\sigma)}  \quad \text{for } \delta > 0. $$
  <p>Let $\cE_\delta$ be the functional such that $-\frac{\ud}{\ud t} \cV_\delta (\cP_t f ) = \cE_\delta (\cP_t f )$.</p>
  <div class="box"><strong>Lemma</strong> Let (A0)–(A2) hold (see next slide). For $\delta$ small enough,
    <ol>
      <li>$\exists \nu > 0$ such that $\cE_\delta (f) \geq \nu \cV_\delta (f)$ for all $f$ with $\mu_\sigma(f) = 0$.</li>
      <li>$\exists c, C > 0$ such that $c\|f \|_{L^2( \mu_\sigma)}^2\leq \cV_\delta (f) \leq C\|f \|_{L^2( \mu_\sigma)}^2$ for all $f \in L^2(\mu_\sigma)$.</li>
    </ol>
  </div>
</section>

<section class="dense">
  <p class="section-label">Towards heavy tails</p>
  <h2>Results: II</h2>
  <p><strong>(A0) Weighted Poincaré inequality:</strong>
     ${\color{#3C8031}m}\norm{g}^2_{\color{blue}L^2(\mu)} \leq\int {\color{red}\sigma^2}|\nabla g|^2\,{\color{blue}\ud\mu}$</p>
  <p><strong>(A1) Tempering bounds:</strong>
     $|\nabla\sigma|, \sigma|\nabla^2\sigma|_F, \sigma|{\nabla U}|\le M\lt \infty $</p>
  <p><strong>(A2) Weighted curvature lower bound:</strong>
     ${\color{red}\sigma^2}{\color{blue}\nabla^2U}\succeq-{\color{orange}K}I_d$</p>
  <div class="box"><strong>Theorem</strong> <span class="cite">[<a href="#/references">MN26</a>]</span> Under (A0)–(A2),
    $$\norm{\cP_t f}_{L^2(\mu_\sigma)}^2 \le 3e^{-\nu t}\norm f_{L^2(\mu_\sigma)}^2, \qquad \text{$f$ with $\mu_\sigma(f) = 0$.}$$
    With $K_0 \lesssim d^3 M^2 {\color{#3C8031}m^{-1}}{\color{orange} K} $, the explicit rate is
    $$\nu^{-1}=\frac{3}{\lambda_{\rr}} \left[ 4+\left( 2\sqrt{K_0}+\frac{\lambda_{\rr}}{2\sqrt {\color{#3C8031} m}} \right)^2 \right].$$
  </div>
</section>

<!-- ===================== References ===================== -->
<section id="references">
  <h2>References</h2>
  <ul class="refs">
    <li><span class="label">[ADW21]</span>Christophe Andrieu et al. Subgeometric hypocoercivity for piecewise-deterministic Markov process Monte Carlo methods. <em>Electronic Journal of Probability</em>, 2021. <a href="https://doi.org/10.1214/21-EJP643">doi</a></li>
    <li><span class="label">[Alb+24]</span>Dallas Albritton et al. Variational methods for the kinetic Fokker–Planck equation. <em>Analysis &amp; PDE</em>, 2024. <a href="https://doi.org/10.2140/apde.2024.17.1953">doi</a></li>
    <li><span class="label">[And+26]</span>Christophe Andrieu et al. Weak Poincaré inequalities for Markov chains: Theory and applications. <em>The Annals of Applied Probability</em>, 2026. <a href="https://doi.org/10.1214/25-AAP2185">doi</a></li>
    <li><span class="label">[DMS10]</span>Jean Dolbeault et al. Hypocoercivity for linear kinetic equations conserving mass. <em>Transactions of the American Mathematical Society</em>, 2010. <a href="https://doi.org/10.1090/S0002-9947-2015-06012-7">doi</a></li>
    <li><span class="label">[Ebe+25]</span>Andreas Eberle et al. Convergence of non-reversible Markov processes via lifting and flow Poincaré inequality. arXiv:2503.04238, 2025. <a href="https://arxiv.org/abs/2503.04238">arXiv</a></li>
    <li><span class="label">[EL26]</span>Andreas Eberle and Francis Lörler. Non-reversible lifts of reversible diffusion processes and relaxation times. <em>Probability Theory and Related Fields</em>, 2026. <a href="https://doi.org/10.1007/s00440-024-01308-x">doi</a></li>
    <li><span class="label">[FLL26]</span>Zexi Fan et al. Sharp hypocoercive convergence estimates for underdamped Langevin dynamics via the modified $L^2$ method. arXiv:2604.10068, 2026. <a href="https://arxiv.org/abs/2604.10068">arXiv</a></li>
    <li><span class="label">[MN26]</span>Aleksandar Mijatović and Vinayak Niraj. Hypocoercivity of Tempered Bouncy Particle Samplers for Heavy-Tailed Targets. arXiv:2608.29657, 2026. <a href="https://arxiv.org/abs/2608.29657">arXiv</a></li>
    <li><span class="label">[RR23]</span>Gareth O. Roberts and Jeffrey S. Rosenthal. Polynomial Convergence Rates of Piecewise Deterministic Markov Processes. <em>Methodology and Computing in Applied Probability</em>, 2023. <a href="https://doi.org/10.1007/s11009-023-09977-2">doi</a></li>
    <li><span class="label">[Vil06]</span>C. Villani. Hypocoercivity. arXiv:math/0609050, 2006. <a href="https://arxiv.org/abs/math/0609050">arXiv</a></li>
  </ul>
</section>
