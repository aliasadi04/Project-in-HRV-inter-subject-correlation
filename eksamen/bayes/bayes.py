# %%
import numpy as np
import scipy


# %%

# Midterm: Question A2

"""
A cat sits in complete darkness in front of two holes 20 cm apart. The holes are very
small. The cat knows the location of the holes. It also knows that for every mouse that
comes out of the left hole three mice comes out of the right hole. The occurrence of
mice coming out of the holes seems quite random. The cat now hears a mouse squeak.
The location of the mouse appears (to the cat) to be between the holes: 5 cm from the
left hole and 15 cm from the right hole. There are no mice outside of the holes, so the
cat knows that the sound must come from one of the holes.

The cat's auditory system is not quite accurate so its estimate of the location of a
mouse squeak varies around the true location as a normal distribution with a standard
deviation of 10 cm.

What is the cat's posterior probability for the mouse coming out of each one of
the holes? Describe how you arrived at the result in detail.
"""


# Olivers solution:
print("Oliver's solution:")

norm_cdf_w1 = 1 - scipy.stats.norm.cdf(5, 0, 10) 
norm_cdf_w2 = scipy.stats.norm.cdf(5, 20, 10)

print(norm_cdf_w1*1/5, norm_cdf_w2) # Choose the larger one

# Facit solution: In text

""" 
Let the location of the left hole be 0 and the location of the right hole 20. Then the
perceived location of the sound is x=5.
I want to calculate the posterior probability P(h_left I x=5) and P(h_right I x=5) where
h_left and h_right indicate a mouse coming out of left and right holes respectively.
I will use Bayes’ rule, so I need to know the likelihoods P(x=5 I h_left) and P(x=5 I h_right).
They are given by Gaussians so that P(x=5 I h_left) = f(5, mu=0, sigma = 10)= 0.035 and
P(x=5 I h_right) = f(5, mu=20, sigma = 10)= 0.013.
The prior is P(h_left) = 0.25 and P(h_right)=0.75, so that “for every mouse that comes out
of the left hole three mice comes out of the right hole”.
The posterior is therefore
P(h_left I x=5) =
P(x=5 I h_left) * P(h_left) / (P(x=5 I h_left) * P(h_left) + P(x=5 I h_right) * P(h_right)) =
0.035* 0.25 / (0.035* 0.25 +0.013*0.75) = 0.475
"""

# Facit solution: In code
print("Facit solution (code):")

likelihood_left = scipy.stats.norm.pdf(5, loc=0, scale=10)
likelihood_right = scipy.stats.norm.pdf(5, loc=20, scale=10)

prior_left = 0.25
prior_right = 0.75

numerator_left = likelihood_left * prior_left
numerator_right = likelihood_right * prior_right

posterior_left = numerator_left / (numerator_left + numerator_right)
posterior_right = numerator_right / (numerator_left + numerator_right)

print("P(h_left | x=5) =", posterior_left)
print("P(h_right | x=5) =", posterior_right)


# %%


"""
3.3.3 Exercise - The use of marginalisation in visual perception

Solve the simple perceptual task facing a monkey in the jungle using a Bayesian approach. Spell out
which terms are posteriors, priors, likelihoods, what terms are being discounted. You can assume that
the reflection spectres follow Gaussian (normal) distributions

1. Out in the jungle, 15% of the juju-fruits are ripe. Ripe juju-fruits are orange, on average reflecting
light with a wavelength of about 600 nm with some variation (standard deviation of 50 nm).
Unripe juju-fruits are green with a wavelength of 500 nm (standard deviation 50 nm). What is
the probability of a juju-fruit reflecting light with a wavelength between 540-550 nm is ripe? Note
that you can calculate the probability of a fruit having a wavelength, w, smaller than some value
using the cumulative Gaussian distribution function (norm.cdf in Numpy or normcdf in Matlab).
"""
priorRipe = 0.15
priorUnripe = 0.85

'''
Finding prior P(Wavelength(540-550) | Ripe)
'''

def cdfRipe(x):
    return scipy.stats.norm.cdf(x, 600, 50)

def cdfUnripe(x):
    return scipy.stats.norm.cdf(x, 500, 50)


'''
Finding Likelihood P(Wavelength(540-550) | Ripe)
'''

likelihoodOfWavelength540to550GivenRipe = cdfRipe(550) - cdfRipe(540)

'''
Finding P(Wavelength(540-550) | Unripe)
'''

likelihoodOfWavelength540to550GivenUnripe = cdfUnripe(550) - cdfUnripe(540)

'''
Finding marginal term P(Wavelength(540 - 550)) via marginalization:
p(Wavelength(540 - 550)) = P(Wavelength(540-550) | Ripe) * P(Ripe) + P(Wavelength(540-550) | Unripe) * P(Unripe)
'''
marginalWavelength540to550 = likelihoodOfWavelength540to550GivenRipe * priorRipe + likelihoodOfWavelength540to550GivenUnripe * priorUnripe


'''
Finding posterior P(Ripe | Wavelength(540-550)) via Bayes Theorem:
P(Ripe | Wavelength(540-550)) = P(Wavelength(540-550) | Ripe) * P(Ripe) / P(Wavelength(540-550))
'''
posteriorRipeGivenWavelength540to550 = likelihoodOfWavelength540to550GivenRipe * priorRipe / marginalWavelength540to550

print("P(Ripe | Wavelength(540-550)) =", posteriorRipeGivenWavelength540to550)

"""
2. Only 10% of the fruits in the jungle are juju-fruits. 50% are mongo berries. 80% of the mongo
berries are ripe. When ripe, mongo berries reflect light with a wavelength of 580 nm (standard
deviation 20). When unripe, they reflect light with a wavelength of 520 nm (standard deviation
20). The remaining fruits are all chakavas. Only 10% of the chakavas are ripe. When they are
ripe, they reflect light with a wavelength of 400 nm (standard deviation 100). When they are
unripe, they reflect light with a wavelength of 550 nm (standard deviation 100). What is the
probability that a random fruit is ripe if it reflects light with a wavelength between 540-550 nm?
"""

p_juju = 0.1
p_juju_ripe = 0.15
p_light_juju_ripe = 0.600 * 1000
p_light_juju_ripe_std = 0.050 * 1000
p_light_juju_unripe = 0.500 * 1000
p_light_juju_unripe_std = 0.050 * 1000

p_mongo = 0.5
p_mongo_ripe = 0.8
p_light_mongo_ripe = 0.580 * 1000
p_light_mongo_ripe_std = 0.020 * 1000
p_light_mongo_unripe = 0.520 * 1000
p_light_mongo_unripe_std = 0.020 * 1000

p_chakava = 1 - p_juju - p_mongo # 0.4
p_chakava_ripe = 0.1
p_light_chakava_ripe = 0.400 * 1000
p_light_chakava_ripe_std = 0.100 * 1000
p_light_chakava_unripe = 0.550 * 1000
p_light_chakava_unripe_std = 0.100 * 1000

cdf_diff_light_juju_ripe = lambda a, b: scipy.stats.norm.cdf(b, p_light_juju_ripe, p_light_juju_ripe_std) - scipy.stats.norm.cdf(a, p_light_juju_ripe, p_light_juju_ripe_std)
cdf_diff_light_juju_unripe = lambda a, b: scipy.stats.norm.cdf(b, p_light_juju_unripe, p_light_juju_unripe_std) - scipy.stats.norm.cdf(a, p_light_juju_unripe, p_light_juju_unripe_std)
cdf_diff_light_mongo_ripe = lambda a, b: scipy.stats.norm.cdf(b, p_light_mongo_ripe, p_light_mongo_ripe_std) - scipy.stats.norm.cdf(a, p_light_mongo_ripe, p_light_mongo_ripe_std)
cdf_diff_light_mongo_unripe = lambda a, b: scipy.stats.norm.cdf(b, p_light_mongo_unripe, p_light_mongo_unripe_std) - scipy.stats.norm.cdf(a, p_light_mongo_unripe, p_light_mongo_unripe_std)
cdf_diff_light_chakava_ripe = lambda a, b: scipy.stats.norm.cdf(b, p_light_chakava_ripe, p_light_chakava_ripe_std) - scipy.stats.norm.cdf(a, p_light_chakava_ripe, p_light_chakava_ripe_std)
cdf_diff_light_chakava_unripe = lambda a, b: scipy.stats.norm.cdf(b, p_light_chakava_unripe, p_light_chakava_unripe_std) - scipy.stats.norm.cdf(a, p_light_chakava_unripe, p_light_chakava_unripe_std)

"""
Bayesian calculation of P(Ripe | wavelength in [540,550])

We have three fruit types (Juju, Mongo, Chakava) with priors p_juju, p_mongo, p_chakava.
Each fruit type can be ripe or unripe with given probabilities.
Each (type, ripe/unripe) combination has a Gaussian wavelength distribution.

Goal:
    Compute P(Ripe | W in [540,550]) using Bayes' rule:

        P(Ripe | W) = P(W | Ripe) * P(Ripe) / P(W)

    where
        P(W | Ripe) = sum_over_types P(W | Ripe, type) * P(type | Ripe)
        P(W | Unripe) = sum_over_types P(W | Unripe, type) * P(type | Unripe)

    and
        P(type | Ripe) = P(type) * P(Ripe | type) / P(Ripe)     (by Bayes / definition of conditional)
        P(Ripe) = sum_over_types P(type) * P(Ripe | type)
"""

# ---------------------------
# Step 0: helper CDF-difference functions already defined above:
#   cdf_diff_light_... (take interval a, b and return P(a < W < b) for that (type, ripe/unripe))
# ---------------------------


# ---------------------------
# Step 1: compute marginal prior probability of "Ripe"
# P(Ripe) = sum_type P(type) * P(Ripe | type)
# ---------------------------
p_ripe = (p_juju * p_juju_ripe) + (p_mongo * p_mongo_ripe) + (p_chakava * p_chakava_ripe)
p_unripe = 1.0 - p_ripe

print("P(Ripe) =", p_ripe)
print("P(Unripe) =", p_unripe)
print()


# ---------------------------
# Step 2: compute P(type | Ripe) for each fruit type
# P(type | Ripe) = P(type) * P(Ripe | type) / P(Ripe)
# These are the weights when combining the per-type likelihoods given "Ripe"
# ---------------------------
p_juju_given_ripe = (p_juju * p_juju_ripe) / p_ripe
p_mongo_given_ripe = (p_mongo * p_mongo_ripe) / p_ripe
p_chakava_given_ripe = (p_chakava * p_chakava_ripe) / p_ripe

print("P(Juju | Ripe) =", p_juju_given_ripe)
print("P(Mongo | Ripe) =", p_mongo_given_ripe)
print("P(Chakava | Ripe) =", p_chakava_given_ripe)
print()


# ---------------------------
# Step 3: compute likelihood of the observed interval [540,550] given Ripe
# P(W in [540,550] | Ripe) = sum_type P(W in [540,550] | Ripe, type) * P(type | Ripe)
# ---------------------------
p_540to550_given_ripe_juju = cdf_diff_light_juju_ripe(540, 550)
p_540to550_given_ripe_mongo = cdf_diff_light_mongo_ripe(540, 550)
p_540to550_given_ripe_chakava = cdf_diff_light_chakava_ripe(540, 550)

p_540to550_given_ripe = (
        p_540to550_given_ripe_juju * p_juju_given_ripe
        + p_540to550_given_ripe_mongo * p_mongo_given_ripe
        + p_540to550_given_ripe_chakava * p_chakava_given_ripe
)

print("P([540,550] | Ripe) =", p_540to550_given_ripe)
print()


# ---------------------------
# Step 4: compute P(type | Unripe) for each fruit type
# P(type | Unripe) = P(type) * P(Unripe | type) / P(Unripe)
# These are the weights when combining the per-type likelihoods given "Unripe"
# ---------------------------
p_juju_given_unripe = (p_juju * (1 - p_juju_ripe)) / ( (p_juju * (1 - p_juju_ripe)) + (p_mongo * (1 - p_mongo_ripe)) + (p_chakava * (1 - p_chakava_ripe)) )
p_mongo_given_unripe = (p_mongo * (1 - p_mongo_ripe)) / ( (p_juju * (1 - p_juju_ripe)) + (p_mongo * (1 - p_mongo_ripe)) + (p_chakava * (1 - p_chakava_ripe)) )
p_chakava_given_unripe = (p_chakava * (1 - p_chakava_ripe)) / ( (p_juju * (1 - p_juju_ripe)) + (p_mongo * (1 - p_mongo_ripe)) + (p_chakava * (1 - p_chakava_ripe)) )

print("P(Juju | Unripe) =", p_juju_given_unripe)
print("P(Mongo | Unripe) =", p_mongo_given_unripe)
print("P(Chakava | Unripe) =", p_chakava_given_unripe)
print()


# ---------------------------
# Step 5: compute likelihood of interval [540,550] given Unripe
# P(W in [540,550] | Unripe) = sum_type P(W in [540,550] | Unripe, type) * P(type | Unripe)
# ---------------------------
p_540to550_given_unripe_juju = cdf_diff_light_juju_unripe(540, 550)
p_540to550_given_unripe_mongo = cdf_diff_light_mongo_unripe(540, 550)
p_540to550_given_unripe_chakava = cdf_diff_light_chakava_unripe(540, 550)

p_540to550_given_unripe = (
        p_540to550_given_unripe_juju * p_juju_given_unripe
        + p_540to550_given_unripe_mongo * p_mongo_given_unripe
        + p_540to550_given_unripe_chakava * p_chakava_given_unripe
)

print("P([540,550] | Unripe) =", p_540to550_given_unripe)
print()


# ---------------------------
# Step 6: marginal likelihood P(W in [540,550])
# P(W) = P(W | Ripe)*P(Ripe) + P(W | Unripe)*P(Unripe)
# ---------------------------
p_540to550 = (p_540to550_given_ripe * p_ripe) + (p_540to550_given_unripe * p_unripe)

print("P([540,550]) =", p_540to550)
print()


# ---------------------------
# Step 7: final posterior via Bayes' rule
# P(Ripe | W) = P(W | Ripe) * P(Ripe) / P(W)
# ---------------------------
p_ripe_given_540to550 = (p_540to550_given_ripe * p_ripe) / p_540to550

print("P(Ripe | W in [540,550]) =", p_ripe_given_540to550)
# ---------------------------
# end
# ---------------------------

# %% 