---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Maximum likelihood estimator]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.X3"]
ontology_id: "STAT132.X3"
kind: "method"
lectures: []
source: "DeGroot 7.6, homework"
certified: false
generated_by: "ontology_render.py"
---

# Numerical MLE (Newton's method, EM)

> [!abstract] STAT 132 ontology · `STAT132.X3` · method · L · hub [[STAT 132 Ontology]] · certified: no

- **Means:** When $\ell'(\theta)=0$ has no [[closed form]]. Newton: $\theta_{k+1}=\theta_k-\ell'(\theta_k)/\ell''(\theta_k)$. EM: alternate expected complete-data [[log-likelihood]] (E) and its maximizer (M).

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Population, sample, parameter, statistic, estimator]] → [[Likelihood Function]] → [[Maximum likelihood estimator]]

## Practice (3)

- [[EM Algorithm for a Mixture of Two Normals]]: M-step for a two-normal mixture
- [[EM Algorithm for Heights and Weights (Missing Data)]]: E-step for a missing coordinate
- [[Newton's Method for Gamma Shape MLE]]: One Newton step with digamma and trigamma

## Related notes

[[Newton's Method]], [[EM Algorithm]]

Source: DeGroot 7.6, homework. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
